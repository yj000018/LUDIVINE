import Foundation
import AppKit
import PDFKit
let root = URL(fileURLWithPath: CommandLine.arguments[1])
let manifest = try JSONSerialization.jsonObject(with: Data(contentsOf: root.appendingPathComponent("_recovery/native-embedded/MANIFEST.json"))) as! [String: Any]
let rows = manifest["artifacts"] as! [[String: Any]]
let preview = URL(fileURLWithPath: CommandLine.arguments[2])
try FileManager.default.createDirectory(at: preview, withIntermediateDirectories: true)
var results = [[String: Any]]()
for row in rows {
 let path = row["path"] as! String
 let url = root.appendingPathComponent(path)
 var result: [String: Any] = ["path": path]
 if url.pathExtension == "pdf" {
  guard let document = PDFDocument(url: url), !document.isLocked, document.pageCount > 0, let page = document.page(at: 0) else { fatalError("PDF unreadable") }
  result["pages"] = document.pageCount
  let image = page.thumbnail(of: NSSize(width: 600, height: 800), for: .mediaBox)
  guard let data = image.tiffRepresentation, let bitmap = NSBitmapImageRep(data: data), let png = bitmap.representation(using: .png, properties: [:]) else { fatalError("PDF preview failed") }
  let filename = (row["uuid"] as! String) + "-" + url.lastPathComponent + ".png"
  try png.write(to: preview.appendingPathComponent(filename), options: .withoutOverwriting)
  result["first_page_preview"] = preview.appendingPathComponent(filename).path
 } else {
  guard let image = NSImage(contentsOf: url), let cg = image.cgImage(forProposedRect: nil, context: nil, hints: nil) else { fatalError("Raster unreadable") }
  result["width"] = cg.width; result["height"] = cg.height
 }
 result["opened_successfully"] = true
 results.append(result)
}
let data = try JSONSerialization.data(withJSONObject: ["reader": "macOS AppKit / PDFKit", "files": results], options: [.prettyPrinted, .sortedKeys])
print(String(decoding: data, as: UTF8.self))
