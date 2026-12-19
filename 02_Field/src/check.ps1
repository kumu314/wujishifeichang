param([string]$Out,[string]$Godot,[string]$Proto,[string]$Lab)
$ErrorActionPreference='Stop'
$env:APPDATA=$env:LOCALAPPDATA=$env:TMP=$env:TEMP=(Split-Path $Lab)
$env:PYTHONDONTWRITEBYTECODE='1'
$env:PYTHONUTF8='1'
New-Item -ItemType Directory -Path "$Lab/assets","$Lab/parts","$Out/qa" -Force | Out-Null
foreach($f in 'project.godot','main.tscn','main.gd') {Copy-Item -LiteralPath "$Proto/$f" -Destination $Lab}
foreach($f in 'interface.otf','NOTO-LICENSE.txt') {
 $src="$Proto/$f"
 if(!(Test-Path -LiteralPath $src)){$src="$Proto/assets/$f"}
 Copy-Item -LiteralPath $src -Destination "$Lab/assets"
}
foreach($sub in 'assets','parts'){Get-ChildItem -LiteralPath "$Out/$sub" -Filter '*.glb' | Copy-Item -Destination "$Lab/$sub"}
Copy-Item -LiteralPath "$PSScriptRoot/inspect.gd" -Destination $Lab
& $Godot --headless --path $Lab --log-file "$Lab/import.log" --editor --import *> "$Lab/import.txt"
if ($LASTEXITCODE) {Get-Content "$Lab/import.txt" -Tail 15;throw "import $LASTEXITCODE"}
& $Godot --headless --path $Lab --log-file "$Lab/check.log" --script res://inspect.gd *> "$Out/qa/godot.txt"
$rc=$LASTEXITCODE
Get-Content "$Out/qa/godot.txt" -Tail 18
if ($rc) {throw "inspect $rc"}

