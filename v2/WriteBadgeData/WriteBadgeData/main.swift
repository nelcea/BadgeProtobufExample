import Foundation
import SwiftProtobuf

let badge = BadgeInfo.with {
    $0.name = "Eric Bariaux"
    $0.company = "Nelcea"
    $0.mastodon = "@ebariaux@mastodon.social"
    $0.role = Role.speaker
    $0.editions = 1
}

let binaryData: Data = try badge.serializedBytes()
let url = URL(filePath: "badge-v2.bin",
              directoryHint:.notDirectory,
              relativeTo: URL(filePath: "/tmp", directoryHint: .isDirectory))
try binaryData.write(to: url)
