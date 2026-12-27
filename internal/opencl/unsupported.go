//go:build !windows || !amd64

package opencl

import "errors"

type native struct{}

var errUnsupported = errors.New("OpenCL search requires Windows amd64")

func New() (*Device, error)                    { return nil, errUnsupported }
func (*Device) Build(string) error             { return errUnsupported }
func (*Device) Alloc(int) (Buffer, error)      { return Buffer{}, errUnsupported }
func (*Device) Read(Buffer, int, []byte) error { return errUnsupported }
func (*Device) Write(Buffer, []byte) error     { return errUnsupported }
func (*Device) Run(int, int, ...any) error     { return errUnsupported }
func (*Device) Close()                         {}
