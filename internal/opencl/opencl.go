// Package opencl runs the search kernel in one in-order OpenCL queue.
// The device, its kernel arguments and all buffers belong to a single caller.
package opencl

// Device owns all native resources. Do not copy it or use it concurrently.
type Device struct {
	Name, Driver string
	native
}

// Buffer is released by its owner's Close.
type Buffer struct {
	owner *Device
	id    uintptr
	size  int
}
