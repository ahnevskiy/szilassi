package opencl

import (
	"errors"
	"fmt"
	"strings"
	"syscall"
	"unsafe"
)

type native struct {
	dll                                     *syscall.DLL
	proc                                    map[string]*syscall.Proc
	device, context, queue, program, kernel uintptr
	nargs                                   uint32
	buffers                                 []uintptr
}

var loadLibraryExW = syscall.NewLazyDLL("kernel32.dll").NewProc("LoadLibraryExW")

// Use the system ICD loader only. Never search the current working directory.
func load() (*syscall.DLL, error) {
	const searchSystem32 = 0x800
	name, _ := syscall.UTF16PtrFromString("OpenCL.dll")
	h, _, err := loadLibraryExW.Call(uintptr(unsafe.Pointer(name)), 0, searchSystem32)
	if h == 0 {
		return nil, fmt.Errorf("load system OpenCL.dll: %w", err)
	}
	return &syscall.DLL{Name: "OpenCL.dll", Handle: syscall.Handle(h)}, nil
}

// OpenCL reports errors with signed 32-bit return codes, not GetLastError.
// Like syscall.Proc.Call, keep pointer arguments alive until the call returns.
//
//go:uintptrescapes
func (d *Device) call(op string, args ...uintptr) error {
	r, _, _ := d.proc[op].Call(args...)
	if code := int32(r); code != 0 {
		return fmt.Errorf("OpenCL %s: %d", op, code)
	}
	return nil
}

func created(op string, handle uintptr, code int32) error {
	if code != 0 || handle == 0 {
		return fmt.Errorf("OpenCL %s: %d (handle %#x)", op, code, handle)
	}
	return nil
}

// New selects the first available little-endian GPU with a compiler.
func New() (*Device, error) {
	dll, err := load()
	if err != nil {
		return nil, err
	}
	d := &Device{native: native{dll: dll, proc: make(map[string]*syscall.Proc)}}
	if err := d.init(); err != nil {
		d.Close()
		return nil, err
	}
	return d, nil
}

func (d *Device) init() error {
	for _, op := range []string{
		"GetPlatformIDs", "GetDeviceIDs", "GetDeviceInfo", "CreateContext", "CreateCommandQueue",
		"CreateProgramWithSource", "BuildProgram", "GetProgramBuildInfo", "CreateKernel", "GetKernelInfo",
		"CreateBuffer", "SetKernelArg", "EnqueueNDRangeKernel", "EnqueueReadBuffer", "EnqueueWriteBuffer",
		"Finish", "ReleaseMemObject", "ReleaseKernel", "ReleaseProgram", "ReleaseCommandQueue", "ReleaseContext",
	} {
		p, err := d.dll.FindProc("cl" + op)
		if err != nil {
			return err
		}
		d.proc[op] = p
	}
	var n uint32
	if err := d.call("GetPlatformIDs", 0, 0, uintptr(unsafe.Pointer(&n))); err != nil {
		return err
	}
	platforms := make([]uintptr, n)
	if n > 0 {
		if err := d.call("GetPlatformIDs", uintptr(n), uintptr(unsafe.Pointer(&platforms[0])), 0); err != nil {
			return err
		}
	}
	const gpu = 1 << 2
	for _, platform := range platforms {
		// A CPU-only platform normally returns CL_DEVICE_NOT_FOUND.
		if err := d.call("GetDeviceIDs", platform, gpu, 0, 0, uintptr(unsafe.Pointer(&n))); err != nil || n == 0 {
			continue
		}
		devices := make([]uintptr, n)
		if err := d.call("GetDeviceIDs", platform, gpu, uintptr(n), uintptr(unsafe.Pointer(&devices[0])), 0); err != nil {
			return err
		}
		for _, dev := range devices {
			if d.usable(dev) {
				return d.open(dev)
			}
		}
	}
	return errors.New("OpenCL: no available little-endian GPU with a compiler")
}

func (d *Device) usable(dev uintptr) bool {
	const littleEndian, available, compiler = 0x1026, 0x1027, 0x1028
	for _, key := range []uintptr{littleEndian, available, compiler} {
		var ok uint32
		if err := d.call("GetDeviceInfo", dev, key, 4, uintptr(unsafe.Pointer(&ok)), 0); err != nil || ok == 0 {
			return false
		}
	}
	return true
}

func (d *Device) open(dev uintptr) error {
	d.device = dev
	for key, dst := range map[uintptr]*string{0x102B: &d.Name, 0x102D: &d.Driver} {
		var n uintptr
		if err := d.call("GetDeviceInfo", dev, key, 0, 0, uintptr(unsafe.Pointer(&n))); err != nil {
			return err
		}
		b := make([]byte, n)
		if err := d.call("GetDeviceInfo", dev, key, n, uintptr(unsafe.Pointer(unsafe.SliceData(b))), 0); err != nil {
			return err
		}
		*dst = strings.TrimRight(string(b), "\x00")
	}
	var code int32
	d.context, _, _ = d.proc["CreateContext"].Call(0, 1, uintptr(unsafe.Pointer(&dev)), 0, 0, uintptr(unsafe.Pointer(&code)))
	if err := created("CreateContext", d.context, code); err != nil {
		return err
	}
	d.queue, _, _ = d.proc["CreateCommandQueue"].Call(d.context, dev, 0, uintptr(unsafe.Pointer(&code)))
	return created("CreateCommandQueue", d.queue, code)
}

// Build compiles one OpenCL C 1.2 program with a kernel named search.
func (d *Device) Build(source string) error {
	if d.context == 0 || d.program != 0 {
		return errors.New("OpenCL: device closed or program already created")
	}
	src, err := syscall.BytePtrFromString(source)
	if err != nil {
		return fmt.Errorf("OpenCL source: %w", err)
	}
	var code int32
	d.program, _, _ = d.proc["CreateProgramWithSource"].Call(d.context, 1, uintptr(unsafe.Pointer(&src)), 0, uintptr(unsafe.Pointer(&code)))
	if err := created("CreateProgramWithSource", d.program, code); err != nil {
		return err
	}
	options, _ := syscall.BytePtrFromString("-cl-std=CL1.2")
	if err := d.call("BuildProgram", d.program, 0, 0, uintptr(unsafe.Pointer(options)), 0, 0); err != nil {
		return fmt.Errorf("%w on %s: %s", err, d.Name, d.buildLog())
	}
	name, _ := syscall.BytePtrFromString("search")
	d.kernel, _, _ = d.proc["CreateKernel"].Call(d.program, uintptr(unsafe.Pointer(name)), uintptr(unsafe.Pointer(&code)))
	if err := created("CreateKernel", d.kernel, code); err != nil {
		return err
	}
	const kernelNumArgs = 0x1191
	return d.call("GetKernelInfo", d.kernel, kernelNumArgs, 4, uintptr(unsafe.Pointer(&d.nargs)), 0)
}

func (d *Device) buildLog() string {
	const log = 0x1183
	var n uintptr
	if err := d.call("GetProgramBuildInfo", d.program, d.device, log, 0, 0, uintptr(unsafe.Pointer(&n))); err != nil {
		return err.Error()
	}
	b := make([]byte, n)
	if err := d.call("GetProgramBuildInfo", d.program, d.device, log, n, uintptr(unsafe.Pointer(unsafe.SliceData(b))), 0); err != nil {
		return err.Error()
	}
	return strings.TrimRight(string(b), "\x00")
}

func (d *Device) Alloc(bytes int) (Buffer, error) {
	if d.context == 0 || bytes <= 0 {
		return Buffer{}, errors.New("OpenCL: device closed or invalid buffer size")
	}
	const readWrite = 1
	var code int32
	id, _, _ := d.proc["CreateBuffer"].Call(d.context, readWrite, uintptr(bytes), 0, uintptr(unsafe.Pointer(&code)))
	if err := created("CreateBuffer", id, code); err != nil {
		return Buffer{}, err
	}
	d.buffers = append(d.buffers, id)
	return Buffer{d, id, bytes}, nil
}

func (d *Device) Read(buf Buffer, offset int, data []byte) error {
	return d.transfer("EnqueueReadBuffer", buf, offset, data)
}

func (d *Device) Write(buf Buffer, data []byte) error {
	return d.transfer("EnqueueWriteBuffer", buf, 0, data)
}

func (d *Device) transfer(op string, buf Buffer, offset int, data []byte) error {
	if d.queue == 0 || buf.owner != d || offset < 0 || offset > buf.size-len(data) {
		return fmt.Errorf("OpenCL %s: invalid buffer or byte range", op)
	}
	if len(data) == 0 {
		return nil
	}
	// Blocking transfers keep the driver from holding Go pointers after return.
	const blocking = 1
	return d.call(op, d.queue, buf.id, blocking, uintptr(offset), uintptr(len(data)), uintptr(unsafe.Pointer(&data[0])), 0, 0, 0)
}

// Run enqueues a one-dimensional dispatch. A subsequent blocking Read waits
// for all preceding commands on this in-order queue.
func (d *Device) Run(global, local int, args ...any) error {
	if d.kernel == 0 || global <= 0 || local <= 0 || global%local != 0 || len(args) != int(d.nargs) {
		return fmt.Errorf("OpenCL: invalid dispatch (global=%d local=%d args=%d, expected %d)", global, local, len(args), d.nargs)
	}
	for i, arg := range args {
		var value uint64
		var size uintptr = 8
		switch v := arg.(type) {
		case Buffer:
			if v.owner != d {
				return fmt.Errorf("OpenCL: invalid buffer for argument %d", i)
			}
			value = uint64(v.id)
		case uint32:
			size = 4
			value = uint64(v)
		case uint64:
			value = v
		default:
			return fmt.Errorf("OpenCL: invalid type %T for argument %d", arg, i)
		}
		if err := d.call("SetKernelArg", d.kernel, uintptr(i), size, uintptr(unsafe.Pointer(&value))); err != nil {
			return fmt.Errorf("argument %d: %w", i, err)
		}
	}
	return d.call("EnqueueNDRangeKernel", d.queue, d.kernel, 1, 0, uintptr(unsafe.Pointer(&global)), uintptr(unsafe.Pointer(&local)), 0, 0, 0)
}

func (d *Device) Close() {
	if d == nil || d.dll == nil {
		return
	}
	if d.queue != 0 {
		d.call("Finish", d.queue)
	}
	for _, id := range d.buffers {
		d.call("ReleaseMemObject", id)
	}
	if d.kernel != 0 {
		d.call("ReleaseKernel", d.kernel)
	}
	if d.program != 0 {
		d.call("ReleaseProgram", d.program)
	}
	if d.queue != 0 {
		d.call("ReleaseCommandQueue", d.queue)
	}
	if d.context != 0 {
		d.call("ReleaseContext", d.context)
	}
	d.dll.Release()
	d.native = native{}
}
