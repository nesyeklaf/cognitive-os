# Choosing a check

- A mock echoes the sender's assumptions. Capture a real request with a local peer and vary framing, cancellation and partial replies.
- Schema generation passes. Send valid, invalid and boundary inputs to the running implementation. Compare observed status and shape with the declared contract.
- A scheduler passes sequential examples. Generate interleavings against a small reference state machine. Track accepted, pending, completed and failed work. Keep failing seeds and shrink the trace.
- A simulation may leak hidden state. Hold visible history, internal state and randomness fixed. Vary only hidden data. Check decisions, then deliberately introduce a dependency in a scratch copy to challenge the test.
- A negative test fails. Check the failure reason. A missing dependency, unrelated timeout or broken fixture does not establish that the check can see the target defect.
