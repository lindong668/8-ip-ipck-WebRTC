@echo off
REM v1.36 - 删除 v1.32 之前遗留的 112 张工具界面截图（部署包里已不存在，仅桌面仓库/线上可能残留）
REM 只删 shots\en 与 shots\zh 两个目录，保留 shots\guides / shots\lab / shots\nav 等 72 张真数据图
cd /d "%~dp0.."
if exist "assets\shots\en" (
  del /q "assets\shots\en\*.png" 2>nul
  rmdir "assets\shots\en" 2>nul
)
if exist "assets\shots\zh" (
  del /q "assets\shots\zh\*.png" 2>nul
  rmdir "assets\shots\zh" 2>nul
)
echo 遗留工具截图已清理；真数据图未动。
