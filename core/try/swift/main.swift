// Calls the core from Swift: the same names and the same number as the app's Python (core/try/expected.py), or it fails.
import Foundation

func madeUp(_ count: Int) -> [UInt8] {
    var seed = 7
    return (0..<count).map { _ in
        seed = (seed * 1_103_515_245 + 12345) % 2_147_483_648
        return UInt8(seed >> 16 & 255)
    }
}

let folded = ["Café", "РОМАШКА", "さくら商事", "Ørsted", "Straße", "Nguyễn Ánh"].map { fold(text: $0) }
precondition(folded == ["cafe", "ромашка", "さくら商事", "orsted", "strasse", "nguyen anh"], "\(folded)")

let data = madeUp(256 * 1001)
let probe = data[256_000...].map { Int8(Int(max($0, 1)) - 128) }
let vectors = try Vectors(dims: 256)
try vectors.add(rows: Data(data[..<256_000]))
var total: UInt32 = 0
for score in try vectors.scores(probe: probe) { total = total &* 31 &+ UInt32(bitPattern: score) }
precondition(total == 3_046_010_828, "\(total)")

let near = nearest(codes: Data(data[..<256_000]), probe: Data(data.suffix(32)), skip: Data(), keep: 20)
let places = near.enumerated().reduce(0) { $0 + ($1.offset + 1) * (Int($1.element.score) * 10000 + Int($1.element.place)) }
precondition(places == 220_042_585, "\(places)")

for _ in 1..<20 { try vectors.add(rows: Data(data[..<256_000])) }
func median(_ work: () throws -> Void) rethrows -> Double {
    var took: [Double] = []
    for _ in 0..<7 {
        let start = DispatchTime.now().uptimeNanoseconds
        try work()
        took.append(Double(DispatchTime.now().uptimeNanoseconds - start) / 1000)
    }
    return took.sorted()[3]
}
let list = try median { _ = try vectors.scores(probe: probe) }
let packed = try median { _ = try vectors.scoresPacked(probe: probe) }
let best = try median { _ = try vectors.best(probe: probe, most: 20) }
let start = DispatchTime.now().uptimeNanoseconds
for _ in 0..<10000 { _ = fold(text: "José Muñoz García") }
let each = Double(DispatchTime.now().uptimeNanoseconds - start) / 10000 / 1000
print("the same as Python; 20,000 scores (median of 7): \(list) us as a list, \(packed) us as bytes, \(best) us the best 20; one fold: \(each) us")
