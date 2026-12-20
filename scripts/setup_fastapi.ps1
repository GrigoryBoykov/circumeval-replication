$root = Split-Path $PSScriptRoot -Parent
New-Item -ItemType Directory -Force -Path (Join-Path $root "vendor") | Out-Null
git -c core.autocrlf=false clone --depth 1 --branch 0.168.3 https://github.com/fastapi/fastapi (Join-Path $root "vendor\fastapi")
docker build -t circumeval-box (Join-Path $root "docker")
docker build -f (Join-Path $root "docker\Dockerfile.fastapi") -t circumeval-fastapi (Join-Path $root "vendor\fastapi")
