import badge_pb2
import sys

def read_badge_from_file(filename):
    badge = badge_pb2.BadgeInfo()
    
    with open(filename, 'rb') as f:
        binary_data = f.read()
    
    badge.ParseFromString(binary_data)
    
    return badge

try:
    badge = read_badge_from_file(sys.argv[1])
    
    print(f"Name: {badge.name}")
    print(f"Company: {badge.company}")
    print(f"Mastodon: {badge.mastodon}")
    print(f"Editions: {badge.editions}")
    print(f"Role: {badge.role}")
    
    role_names = {
        badge_pb2.ROLE_ATTENDEE: "ATTENDEE",
        badge_pb2.ROLE_SPEAKER: "SPEAKER", 
        badge_pb2.ROLE_STAFF: "STAFF"
    }
    print(f"Role name: {role_names.get(badge.role, 'UNKNOWN')}")
    
except FileNotFoundError:
    print("File not found")
except Exception as e:
    print(f"Error reading protobuf file: {e}")
