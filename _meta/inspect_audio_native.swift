import Foundation
import AVFoundation
import CoreMedia
import CryptoKit
let asset = AVURLAsset(url: URL(fileURLWithPath: CommandLine.arguments[1]))
let tracks = asset.tracks(withMediaType: .audio)
guard tracks.count == 1 else { fatalError("Expected one audio track") }
let reader = try AVAssetReader(asset: asset)
let settings: [String: Any] = [AVFormatIDKey: kAudioFormatLinearPCM, AVLinearPCMIsFloatKey: true, AVLinearPCMBitDepthKey: 32, AVLinearPCMIsNonInterleaved: false]
let output = AVAssetReaderTrackOutput(track: tracks[0], outputSettings: settings)
reader.add(output)
guard reader.startReading() else { print("Decoder unavailable: " + String(describing: reader.error)); exit(1) }
var pcm = Data()
while let sample = output.copyNextSampleBuffer() {
    guard let block = CMSampleBufferGetDataBuffer(sample) else { fatalError("Missing PCM block") }
    let length = CMBlockBufferGetDataLength(block)
    var bytes = [UInt8](repeating: 0, count: length)
    let status = bytes.withUnsafeMutableBytes { buffer in CMBlockBufferCopyDataBytes(block, atOffset: 0, dataLength: length, destination: buffer.baseAddress!) }
    guard status == kCMBlockBufferNoErr else { fatalError("PCM copy failed") }
    pcm.append(contentsOf: bytes)
}
guard reader.status == .completed else { fatalError("Reader did not complete") }
var nonzero = 0
var minimum: Float = 0
var maximum: Float = 0
var nonfinite = 0
for offset in stride(from: 0, to: pcm.count, by: 4) {
    let bits = UInt32(pcm[offset]) | UInt32(pcm[offset+1]) << 8 | UInt32(pcm[offset+2]) << 16 | UInt32(pcm[offset+3]) << 24
    let value = Float(bitPattern: bits)
    if !value.isFinite { nonfinite += 1 }
    if value != 0 { nonzero += 1 }
    minimum = min(minimum, value); maximum = max(maximum, value)
}
let result: [String: Any] = ["decoder": "macOS AVFoundation AVAssetReader", "pcm_bytes": pcm.count, "scalar_samples": pcm.count/4, "nonzero_samples": nonzero, "nonfinite_samples": nonfinite, "minimum": minimum, "maximum": maximum, "pcm_sha256": SHA256.hash(data: pcm).map { String(format: "%02x", $0) }.joined()]
let data = try JSONSerialization.data(withJSONObject: result, options: [.sortedKeys])
print(String(decoding: data, as: UTF8.self))
