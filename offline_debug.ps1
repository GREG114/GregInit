# 离线解析 harness：用游戏自己的 JsonFx + schema 类反序列化 mod 文件，
# 游戏里会报什么解析错，这里原样报。
# 用法: powershell -ExecutionPolicy Bypass -File offline_debug.ps1 <mod文件路径> [更多文件...]
param([Parameter(ValueFromRemainingArguments = $true)][string[]]$Files)

$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$managed = 'D:\SteamLibrary\steamapps\common\WanderHeroReborn\WanderHero\WanderHero_Data\Managed'

if (-not $Files -or $Files.Count -eq 0) {
    foreach ($dir in 'character', 'monster', 'roomFeature', 'quest') {
        $Files += Get-ChildItem (Join-Path $root $dir) -File -ErrorAction SilentlyContinue |
            Where-Object { $_.Extension -in '.json', '.txt' } | ForEach-Object FullName
    }
}

function Remove-JsoncComments([string]$s) {
    $sb = New-Object System.Text.StringBuilder
    $inStr = $false; $i = 0; $n = $s.Length
    while ($i -lt $n) {
        $c = $s[$i]
        if ($inStr) {
            [void]$sb.Append($c)
            if ($c -eq '\' -and $i + 1 -lt $n) { [void]$sb.Append($s[$i + 1]); $i += 2; continue }
            if ($c -eq '"') { $inStr = $false }
            $i++; continue
        }
        if ($c -eq '"') { $inStr = $true; [void]$sb.Append($c); $i++; continue }
        if ($c -eq '/' -and $i + 1 -lt $n -and $s[$i + 1] -eq '/') {
            while ($i -lt $n -and $s[$i] -ne "`n") { $i++ }
            continue
        }
        if ($c -eq '/' -and $i + 1 -lt $n -and $s[$i + 1] -eq '*') {
            $j = $s.IndexOf('*/', $i + 2)
            $i = if ($j -lt 0) { $n } else { $j + 2 }
            continue
        }
        [void]$sb.Append($c); $i++
    }
    return ($sb.ToString() -replace ',\s*([}\]])', '$1')
}

$resolve = [System.ResolveEventHandler] {
    param($sender, $e)
    $simple = $e.Name.Split(',')[0]
    $p = Join-Path $script:managed ($simple + '.dll')
    if (Test-Path $p) { return [System.Reflection.Assembly]::LoadFrom($p) }
    return $null
}
[System.AppDomain]::CurrentDomain.add_AssemblyResolve($resolve)

[void][System.Reflection.Assembly]::LoadFrom((Join-Path $managed 'JsonFx.Json.dll'))
$asmSharp = [System.Reflection.Assembly]::LoadFrom((Join-Path $managed 'Assembly-CSharp.dll'))

$schemaFor = @{
    'character'   = 'SoulsGame.Json_XObj'
    'monster'     = 'SoulsGame.Json_XObj'
    'roomFeature' = 'SoulsGame.Json_RoomFeature'
    'quest'       = 'SoulsGame.Json_Quest'
}

$fail = 0
foreach ($file in $Files) {
    $full = if ([System.IO.Path]::IsPathRooted($file)) { $file } else { Join-Path $root $file }
    $dir = Split-Path (Split-Path $full -Parent) -Leaf
    if (-not $schemaFor.ContainsKey($dir)) {
        Write-Host "SKIP $file (无对应 schema)"
        continue
    }
    $schemaType = $asmSharp.GetType($schemaFor[$dir])
    $text = Get-Content $full -Raw -Encoding UTF8
    $clean = Remove-JsoncComments $text

    $target = $schemaType
    if ($clean.TrimStart().StartsWith('[')) { $target = $schemaType.MakeArrayType() }

    Write-Host "==== $file -> $($schemaFor[$dir])"
    try {
        $result = [JsonFx.Json.JsonReader]::Deserialize($clean, $target)
        $items = @($result)
        foreach ($item in $items) {
            $id = $item._id; $tag = $item._tag
            $dataN = if ($item._data) { @($item._data).Count } else { 0 }
            $skillN = if ($item._skills) { @($item._skills).Count } else { 0 }
            Write-Host ("  OK  _id={0}  tag={1}  _data={2}级  _skills={3}" -f $id, $tag, $dataN, $skillN)
        }
        Write-Host ("  共解析 {0} 条" -f $items.Count)
    }
    catch {
        $fail++
        $ex = $_.Exception
        while ($ex.InnerException) { $ex = $ex.InnerException }
        Write-Host "  FAIL  $ex"
    }
}
exit $fail