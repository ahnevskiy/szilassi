@echo off
go build -o szilassi.exe . || exit /b 1
.\szilassi.exe %*
