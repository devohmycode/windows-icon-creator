<#
.SYNOPSIS
    Saves the icon Windows shows for an item (a program, a .lnk, a packaged app, a file) as a
    transparent PNG, to use as the source of a series icon.

.DESCRIPTION
    Asks the shell for the item's image through IShellItemImageFactory (the icon only, never a
    thumbnail), so the result is what File Explorer draws. For "file,index" it extracts that
    icon from the file (SHDefExtractIcon, a negative index is a resource id, as in
    imageres.dll,-109). For an installed application, take its own icon this way instead of
    copying its .ico: the image belongs to the app's publisher, use it on this PC only.

.PARAMETER Target
    What to take the icon of: a path (exe, dll, lnk, any file), "path,index" (dll or exe),
    shell:AppsFolder\<AUMID>, or the AUMID of a packaged app alone
    (Microsoft.WindowsCalculator_8wekyb3d8bbwe!App).
.PARAMETER Out
    The PNG file to write (created or replaced).
.PARAMETER Size
    The side of the square image, in pixels; default 256 (the largest the shell gives).

.EXAMPLE
    pwsh -File extract_icon.ps1 -Target "$env:windir\notepad.exe" -Out notepad.png
.EXAMPLE
    pwsh -File extract_icon.ps1 -Target "Microsoft.WindowsCalculator_8wekyb3d8bbwe!App" -Out calculator.png
.EXAMPLE
    pwsh -File extract_icon.ps1 -Target "$env:windir\System32\imageres.dll,-109" -Out thispc.png
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory)] [string]$Target,
    [Parameter(Mandatory)] [string]$Out,
    [int]$Size = 256
)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing

if (-not ('IconExtract.ShellImage' -as [type])) {
    # the runtime assemblies, not the reference facades the compiler would pick otherwise
    $drawingRefs = @([System.Drawing.Bitmap].Assembly.Location, [System.Drawing.Rectangle].Assembly.Location)
    Add-Type -ReferencedAssemblies $drawingRefs -TypeDefinition @'
using System;
using System.Drawing;
using System.Drawing.Imaging;
using System.Runtime.InteropServices;

namespace IconExtract
{
public static class ShellImage
{
    [StructLayout(LayoutKind.Sequential)]
    public struct SIZE { public int cx; public int cy; }

    [ComImport, InterfaceType(ComInterfaceType.InterfaceIsIUnknown), Guid("bcc18b79-ba16-442f-80c4-8a59c30c463b")]
    interface IShellItemImageFactory { void GetImage(SIZE size, int flags, out IntPtr phbm); }

    [DllImport("shell32.dll", CharSet = CharSet.Unicode, PreserveSig = true)]
    static extern int SHCreateItemFromParsingName([MarshalAs(UnmanagedType.LPWStr)] string path, IntPtr pbc, [MarshalAs(UnmanagedType.LPStruct)] Guid riid, out IShellItemImageFactory ppv);

    [DllImport("shell32.dll", CharSet = CharSet.Unicode, PreserveSig = true)]
    static extern int SHDefExtractIcon([MarshalAs(UnmanagedType.LPWStr)] string file, int index, int flags, out IntPtr large, out IntPtr small, int size);

    [DllImport("gdi32.dll")] static extern bool DeleteObject(IntPtr h);
    [DllImport("gdi32.dll")] static extern IntPtr CreateCompatibleDC(IntPtr dc);
    [DllImport("gdi32.dll")] static extern bool DeleteDC(IntPtr dc);
    [DllImport("gdi32.dll")] static extern IntPtr SelectObject(IntPtr dc, IntPtr h);
    [DllImport("gdi32.dll")] static extern IntPtr CreateDIBSection(IntPtr dc, ref BITMAPINFO bmi, int usage, out IntPtr bits, IntPtr section, int offset);
    [DllImport("gdi32.dll")] static extern int GetDIBits(IntPtr dc, IntPtr hbmp, int start, int lines, IntPtr bits, ref BITMAPINFO bmi, int usage);
    [DllImport("user32.dll")] static extern bool DestroyIcon(IntPtr h);
    [DllImport("user32.dll")] static extern bool DrawIconEx(IntPtr dc, int x, int y, IntPtr hIcon, int cx, int cy, int step, IntPtr brush, int flags);

    [StructLayout(LayoutKind.Sequential)]
    struct BITMAPINFO { public int biSize; public int biWidth; public int biHeight; public short biPlanes; public short biBitCount; public int biCompression; public int biSizeImage; public int biXPelsPerMeter; public int biYPelsPerMeter; public int biClrUsed; public int biClrImportant; }

    // SIIGBF_ICONONLY: the icon even where a thumbnail exists; BIGGERSIZEOK first, some items refuse it
    public static Bitmap ItemImage(string parsingName, int size)
    {
        Guid iid = new Guid("bcc18b79-ba16-442f-80c4-8a59c30c463b");
        IShellItemImageFactory factory;
        int hr = SHCreateItemFromParsingName(parsingName, IntPtr.Zero, iid, out factory);
        if (hr != 0) Marshal.ThrowExceptionForHR(hr);
        IntPtr hbm;
        SIZE s; s.cx = size; s.cy = size;
        try { factory.GetImage(s, 0x1 | 0x4, out hbm); }
        catch (COMException) { factory.GetImage(s, 0x4, out hbm); }
        if (hbm == IntPtr.Zero) throw new InvalidOperationException("The shell returned no image for " + parsingName);
        try
        {
            IntPtr dc = CreateCompatibleDC(IntPtr.Zero);
            try { return DibToBitmap(dc, hbm, size, true); }
            finally { DeleteDC(dc); }
        }
        finally { DeleteObject(hbm); }
    }

    // an icon of a file by index ("imageres.dll,-109": a negative index is a resource id)
    public static Bitmap IconImage(string file, int index, int size)
    {
        IntPtr large, small;
        int hr = SHDefExtractIcon(file, index, 0, out large, out small, size);
        IntPtr h = large != IntPtr.Zero ? large : small;
        if (h == IntPtr.Zero) throw new InvalidOperationException("No icon " + index + " in " + file + " (error " + hr + ").");
        // a zero-filled 32 bpp DIB (transparent), drawn into through a memory DC: DrawIconEx keeps the alpha
        IntPtr dc = CreateCompatibleDC(IntPtr.Zero);
        var bmi = new BITMAPINFO { biSize = 40, biWidth = size, biHeight = -size, biPlanes = 1, biBitCount = 32 };
        IntPtr bits;
        IntPtr hbm = CreateDIBSection(dc, ref bmi, 0, out bits, IntPtr.Zero, 0);
        if (hbm == IntPtr.Zero) { DeleteDC(dc); throw new InvalidOperationException("CreateDIBSection failed."); }
        try
        {
            IntPtr old = SelectObject(dc, hbm);
            DrawIconEx(dc, 0, 0, h, size, size, 0, IntPtr.Zero, 3);   // DI_NORMAL
            SelectObject(dc, old);
            return DibToBitmap(dc, hbm, size, false);
        }
        finally
        {
            DeleteObject(hbm); DeleteDC(dc);
            if (large != IntPtr.Zero) DestroyIcon(large);
            if (small != IntPtr.Zero) DestroyIcon(small);
        }
    }

    // the shell gives a 32 bpp DIB with premultiplied alpha; straighten it for the PNG
    static Bitmap DibToBitmap(IntPtr dc, IntPtr hbm, int size, bool unpremultiply)
    {
        var bmp = new Bitmap(size, size, PixelFormat.Format32bppArgb);
        var rect = new Rectangle(0, 0, size, size);
        var bmi = new BITMAPINFO { biSize = 40, biWidth = size, biHeight = -size, biPlanes = 1, biBitCount = 32 };
        var data = bmp.LockBits(rect, ImageLockMode.WriteOnly, PixelFormat.Format32bppArgb);
        try { if (GetDIBits(dc, hbm, 0, size, data.Scan0, ref bmi, 0) == 0) throw new InvalidOperationException("GetDIBits failed."); }
        finally { bmp.UnlockBits(data); }
        if (unpremultiply) { Unpremultiply(bmp); }
        return bmp;
    }

    static void Unpremultiply(Bitmap bmp)
    {
        var rect = new Rectangle(0, 0, bmp.Width, bmp.Height);
        var data = bmp.LockBits(rect, ImageLockMode.ReadWrite, PixelFormat.Format32bppArgb);
        try
        {
            int stride = Math.Abs(data.Stride);
            var row = new byte[stride];
            for (int y = 0; y < data.Height; y++)
            {
                Marshal.Copy(new IntPtr((long)data.Scan0 + (long)y * data.Stride), row, 0, stride);
                for (int i = 0; i + 3 < stride; i += 4)
                {
                    int a = row[i + 3];
                    if (a == 0 || a == 255) continue;
                    row[i] = (byte)Math.Min(255, row[i] * 255 / a);
                    row[i + 1] = (byte)Math.Min(255, row[i + 1] * 255 / a);
                    row[i + 2] = (byte)Math.Min(255, row[i + 2] * 255 / a);
                }
                Marshal.Copy(row, 0, new IntPtr((long)data.Scan0 + (long)y * data.Stride), stride);
            }
        }
        finally { bmp.UnlockBits(data); }
    }
}
}
'@
}

if ($Size -lt 16 -or $Size -gt 1024) { throw 'Give a -Size between 16 and 1024.' }
$outPath = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Out)
$outDir = Split-Path $outPath -Parent
if ($outDir -and -not (Test-Path -LiteralPath $outDir)) { New-Item -ItemType Directory -Path $outDir -Force | Out-Null }

$expanded = [Environment]::ExpandEnvironmentVariables($Target.Trim())
$bitmap = $null
if ($expanded -match '^(?<file>.+\.(?:dll|exe|cpl|ocx|ico))\s*,\s*(?<idx>-?\d+)\s*$' -and (Test-Path -LiteralPath $Matches.file -PathType Leaf)) {
    $file = (Resolve-Path -LiteralPath $Matches.file).ProviderPath
    $bitmap = [IconExtract.ShellImage]::IconImage($file, [int]$Matches.idx, $Size)
    $from = "$file,$($Matches.idx)"
} else {
    $parsingName = $null
    if ($expanded -like 'shell:*') { $parsingName = $expanded }
    elseif (Test-Path -LiteralPath $expanded) { $parsingName = (Resolve-Path -LiteralPath $expanded).ProviderPath }
    elseif ($expanded -like '*!*') { $parsingName = "shell:AppsFolder\$expanded" }
    else { throw "Not found: $expanded (a path, 'path,index', shell:AppsFolder\<AUMID> or an AUMID)." }
    try { $bitmap = [IconExtract.ShellImage]::ItemImage($parsingName, $Size) }
    catch { throw "The shell gives no icon for '$parsingName': $($_.Exception.Message)" }
    $from = $parsingName
}
try { $bitmap.Save($outPath, [System.Drawing.Imaging.ImageFormat]::Png) }
finally { $bitmap.Dispose() }
"Saved $outPath (${Size}x$Size, from $from)"
