param([ValidateSet('dev','build','export','export:pdf','export:png')][string]$Task='dev')
$ErrorActionPreference='Stop'
$node='C:\Users\tokei\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\bin\node.exe'
$npm='C:\Program Files\nodejs\node_modules\npm\bin\npm-cli.js'
if (-not (Test-Path -LiteralPath $node)) { throw 'Codex Node.js 24.22 runtime was not found.' }
$root=$PSScriptRoot
Push-Location -LiteralPath $root
try {
  & $node $npm run $Task
  if ($LASTEXITCODE -ne 0) { throw "Slidev task failed: $Task" }
  if ($Task -eq 'export') {
    # 工程図の平行四辺形と矢印を、画像からPowerPointの図形・コネクターへ置き換える
    $python='C:\Users\tokei\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'
    if (-not (Test-Path -LiteralPath $python)) { throw 'Codex Python runtime was not found.' }
    $pptx=Join-Path $root 'exports\midterm-editable.pptx'
    $raw=Join-Path $root 'exports\midterm-editable.raw.pptx'
    Move-Item -LiteralPath $pptx -Destination $raw -Force
    & $python (Join-Path $root 'scripts\native_flow_shapes.py') $raw $pptx (Join-Path $root 'exports\midterm-editable.flow-shapes.json')
    if ($LASTEXITCODE -ne 0) { throw 'Flow shape replacement failed' }
  }
} finally { Pop-Location }
