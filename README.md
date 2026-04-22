# SignSetu QA Test – Automation & Bug Report

## Testing Strategy

For this assignment, I used Python (`requests`) to automate API testing.
My aim was not just to check functionality, but also to **find where the system breaks**.

* Automated flow: Auth → Create Video → Process → Check Status → Get Captions
* Used **unique `candidate_id` (UUID)** for each run
* Stored `token` and `video_id` dynamically
* Added **retry logic** to handle connection errors
* Created tests for both normal and failure cases

---

## Handling Asynchronous Nature

Since caption processing is async, I used **polling**:

* Repeatedly called `GET /api/videos/{id}`
* Used `sleep()` between requests
* Checked for `"completed"` status

### Issues faced:

* Token expires in 5 seconds → breaks polling
* Re-auth is blocked → cannot recover
* Status updates are inconsistent

---

## Bugs Found

### 1. Token Expiry

* Token valid only for 5 seconds
* Breaks async flow

---

### 2. StateCollision

* Cannot re-authenticate with same `candidate_id`
* Prevents token refresh

---

### 3. Deadlock Issue

* Token expires + re-auth blocked
  System gets stuck

---

###  4. Misleading Errors

* `"Video not found"` shown for auth issues

---

###  5. Connection Instability

* Faced `ConnectionResetError (10054)` during testing

---

##  Conclusion

The API works for simple cases but fails in real scenarios due to:

* Short token expiry
* Strict session handling
* Lack of recovery mechanisms
## Additional Insight

This test suite highlights how the API behaves under real-world conditions such as delays, repeated calls, and unstable connections.
Through this assignment, I focused on not just validating functionality, but also evaluating system robustness and failure handling.
