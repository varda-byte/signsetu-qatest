import requests
import time

BASE_URL = "https://qa-testing-navy.vercel.app"

# generate unique candidate id
candidate_id = f"varda_{int(time.time())}"

headers = {
    "X-Candidate-ID": candidate_id
}

print("🔐 Authenticating...")

# 1. AUTH
auth_res = requests.post(f"{BASE_URL}/api/auth", headers=headers)
token = auth_res.json()["token"]

headers["Authorization"] = f"Bearer {token}"

print("✅ Token received")

# 2. CREATE VIDEO
print("🎥 Creating video...")
video_res = requests.post(f"{BASE_URL}/api/videos", headers=headers)
video_id = video_res.json()["id"]

print(f"✅ Video ID: {video_id}")

# 3. PROCESS CAPTIONS
print("⚙️ Starting caption processing...")
requests.post(f"{BASE_URL}/api/videos/{video_id}/process-captions", headers=headers)

# 4. POLL STATUS
print("⏳ Waiting for processing...")

status = "pending"

while status != "completed":
    time.sleep(1)  # keep it fast

    status_res = requests.get(f"{BASE_URL}/api/videos/{video_id}", headers=headers)
    status_json = status_res.json()

    if "status" in status_json:
        status = status_json["status"]
        print(f"📊 Status: {status}")
    else:
        print("⚠️ Error:", status_json)

# 5. GET CAPTIONS
print("📄 Fetching captions...")
caption_res = requests.get(
    f"{BASE_URL}/api/captions?videoId={video_id}", 
    headers=headers
)

print("✅ Captions:")
print(caption_res.json())

# 6. DELETE VIDEO
print("🧹 Cleaning up...")
requests.delete(f"{BASE_URL}/api/videos/{video_id}", headers=headers)

print("🎉 DONE!")