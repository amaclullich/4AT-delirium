#!/bin/sh
# Downloads the text-to-speech model (Kokoro v1.0, Apache-2.0) and the three fonts (SIL Open Font License).
set -e
cd "$(dirname "$0")"
mkdir -p models fonts
R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f models/kokoro-v1.0.onnx ] || curl -L -o models/kokoro-v1.0.onnx "$R/kokoro-v1.0.onnx"
[ -f models/voices-v1.0.bin ] || curl -L -o models/voices-v1.0.bin "$R/voices-v1.0.bin"
G=https://fonts.gstatic.com/s
curl -sS -o fonts/sourceserif4.woff2 "$G/sourceserif4/v14/vEFI2_tTDB4M7-auWDN0ahZJW1gb8tc.woff2"
curl -sS -o fonts/sourceserif4-italic.woff2 "$G/sourceserif4/v14/vEFK2_tTDB4M7-auWDN0ahZJW1gewtW_Wg.woff2"
curl -sS -o fonts/atkinson-next.woff2 "$G/atkinsonhyperlegiblenext/v7/NaPNcYPdHfdVxJw0IfIP0lvYFqijb-UxCtm5_wdGseiJn3o.woff2"
echo "Models and fonts are in place."
