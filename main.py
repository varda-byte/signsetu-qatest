from tester import APITester
import time

# ✅ 1. HAPPY FLOW
def test_happy_flow():
    print("\n✅ TEST 1: Happy Flow")

    t = APITester()
    t.auth()
    t.create_video()
    t.process()

    for _ in range(6):
        status = t.get_status()
        print("📊 Status:", status)

        if status.get("status") == "completed":
            break

        time.sleep(1)

    t.get_captions()


# 🔥 2. TOKEN EXPIRY
def test_token_expiry():
    print("\n🔥 TEST 2: Token Expiry")

    t = APITester()
    t.auth()

    time.sleep(6)  # force expiry
    t.create_video()


# 🔥 3. STATE COLLISION
def test_state_collision():
    print("\n🔥 TEST 3: StateCollision")

    t = APITester()
    t.auth()
    t.auth()  # re-auth same ID


# 🔥 4. INVALID VIDEO
def test_invalid_video():
    print("\n🔥 TEST 4: Invalid Video")

    t = APITester()
    t.auth()
    t.video_id = "fake-id"

    print("📊", t.get_status())


# 🔥 5. DOUBLE PROCESSING
def test_double_processing():
    print("\n🔥 TEST 5: Double Processing")

    t = APITester()
    t.auth()
    t.create_video()

    t.process()
    t.process()  # repeat


# 🚀 RUN ALL TESTS
if __name__ == "__main__":
    test_happy_flow()
    test_token_expiry()
    test_state_collision()
    test_invalid_video()
    test_double_processing()