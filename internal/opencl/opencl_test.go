package opencl

import (
	"encoding/binary"
	"os"
	"strings"
	"testing"
)

func TestClosedDevice(t *testing.T) {
	var d Device
	d.Close()
	if d.Build("") == nil || d.Run(1, 1) == nil || d.Read(Buffer{}, 0, nil) == nil || d.Write(Buffer{}, nil) == nil {
		t.Fatal("operation accepted on a closed device")
	}
	if _, err := d.Alloc(1); err == nil {
		t.Fatal("allocation on closed device")
	}
}

func TestOpenCL(t *testing.T) {
	if os.Getenv("SZILASSI_GPU_TEST") != "1" {
		t.Skip("set SZILASSI_GPU_TEST=1 to run on a GPU")
	}
	d, err := New()
	if err != nil {
		t.Fatal(err)
	}
	defer d.Close()
	t.Log(d.Name, d.Driver)
	if err = d.Build(`__kernel void search(uint base, ulong extra, __global ulong *out) {
		uint i = get_global_id(0);
		out[i] += extra + base * i;
	}`); err != nil {
		t.Fatal(err)
	}
	buf, err := d.Alloc(8 * 256)
	if err != nil {
		t.Fatal(err)
	}
	data := make([]byte, 8*256)
	for i := range 256 {
		binary.LittleEndian.PutUint64(data[i*8:], uint64(i+1))
	}
	if err := d.Write(buf, data); err != nil {
		t.Fatal(err)
	}
	const extra uint64 = 0x1234567887654321
	if err := d.Run(256, 64, uint32(3), extra, buf); err != nil {
		t.Fatal(err)
	}
	if err := d.Read(buf, 8*17, data[:8*239]); err != nil {
		t.Fatal(err)
	}
	for i := 17; i < 256; i++ {
		if got, want := binary.LittleEndian.Uint64(data[(i-17)*8:]), extra+uint64(4*i+1); got != want {
			t.Fatalf("out[%d]=%d, want %d", i, got, want)
		}
	}
	if d.Run(256, 64, uint32(3), extra) == nil || d.Run(255, 64, uint32(3), extra, buf) == nil || d.Read(buf, 1, data) == nil {
		t.Fatal("accepted stale arguments, invalid dispatch or buffer overflow")
	}
	d.Close()
	d.Close()
	if d.Read(buf, 0, data) == nil {
		t.Fatal("read after Close")
	}
}

func TestBuildLog(t *testing.T) {
	if os.Getenv("SZILASSI_GPU_TEST") != "1" {
		t.Skip("set SZILASSI_GPU_TEST=1 to run on a GPU")
	}
	d, err := New()
	if err != nil {
		t.Fatal(err)
	}
	defer d.Close()
	err = d.Build("#error missing_search_kernel")
	if err == nil || !strings.Contains(err.Error(), "missing_search_kernel") {
		t.Fatalf("expected compiler diagnostic, got %v", err)
	}
}
