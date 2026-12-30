Clinic WhatsApp assistant: build plan
30 December 2026
For agentic workers: use superpowers:subagent-driven-development or superpowers:executing-plans, task by task.
Goal: a one-clinic WhatsApp front-desk assistant for booking, clinic information, reminders and staff takeover.
Architecture: one web service. Code handles consent, emergencies and handover before the model sees a message. The model acts only through fixed functions.
Stack: Python 3.12, FastAPI, SQLite, pytest, Google Calendar API, WhatsApp Cloud API, Claude API (model set by MODEL_ID).
Spec: pilot design
Global constraints
• No diagnosis, medical advice, triage, payments, records or test results.
• Store only name, phone, appointment details, consent, and chat text with a deletion period.
• Clinic facts come only from clinic.yaml. Confirm a booking only after it is saved.
• Messages outside the 24-hour window use approved templates.
• Assumed until the clinic confirms: one appointment at a time, English only, times in clinic.yaml’s timezone.
Review focus
• The same webhook delivered twice must act once (task 1).
• A voice note or image gets a request to type, and staff are alerted (task 2).
• Two patients choosing one slot: only one gets it (task 3).
• A time staff blocked by hand in the calendar is never offered (task 3).
• A patient who declines consent is not stored beyond the refusal and can reach a person (task 2).
Task 1: Receive and send messages
Files: app/main.py, app/whatsapp.py, app/db.py, tests/test_webhook.py
Produces: Inbound(id: str, phone: str, kind: str, text: str), send_text(phone: str, body: str) -> None, send_template(phone: str, name: str, params: list[str]) -> None
[ ] Write failing tests: test_bad_signature_rejected (403), test_verify_returns_challenge (200, body equals hub.challenge), test_duplicate_id_handled_once (handler called once).
[ ] Implement GET and POST /webhook, checking X-Hub-Signature-256, and store seen message IDs.
[ ] Run pytest tests/test_webhook.py; all pass. Commit.
Task 2: Safety gate, consent and handover
Files: app/gate.py, clinic.yaml, tests/test_gate.py
Produces: gate(msg: Inbound) -> Literal["handled", "pass"], hand_over(phone: str, reason: str) -> None, release(phone: str) -> None
[ ] Write failing tests: test_emergency_sends_fixed_reply_and_alerts (even before consent), test_first_message_asks_consent, test_declined_consent_stores_only_refusal, test_voice_note_asks_to_type_and_alerts, test_silent_while_staff_hold_chat.
[ ] Implement the checks in this order: staff holds chat, emergency phrases, consent, non-text. Emergency phrases and reply text live in clinic.yaml and need clinical approval.
[ ] Run pytest tests/test_gate.py; all pass. Commit.
Task 3: Booking
Files: app/booking.py, app/calendar_client.py, tests/test_booking.py
Produces: free_slots(day: date) -> list[datetime], book(phone: str, name: str, start: datetime) -> str, reschedule(booking_id: str, phone: str, start: datetime) -> None, cancel(booking_id: str, phone: str) -> None; raises SlotTaken, NotOwner
[ ] Write failing tests with a fake calendar: test_second_booking_of_slot_raises, test_manual_calendar_block_not_offered, test_calendar_failure_saves_nothing, test_cannot_cancel_another_patients_booking, test_failed_reschedule_keeps_old_slot.
[ ] Implement, reserving each slot with a unique database row before writing to Google Calendar, and releasing it if the write fails.
[ ] Run pytest tests/test_booking.py; all pass. Commit.
Task 4: Assistant
Files: app/agent.py, app/tools.py, tests/test_agent.py
Consumes: tasks 2 and 3. Produces: reply(msg: Inbound) -> str
[ ] Write failing tests with a scripted model: test_tool_uses_sender_phone_not_model_argument, test_unknown_fact_hands_over, test_model_error_hands_over, test_no_confirmation_when_booking_fails.
[ ] Implement the tool loop with free_slots, book, reschedule, cancel, clinic_info and hand_over. Cap it at 5 tool calls, then hand over. Booking confirmations are built by code.
[ ] Add evals/clinical.txt with real-style clinical and emergency messages, reviewed by the clinic. Every one must reach a person when run against the live model.
[ ] Run pytest tests/test_agent.py; all pass. Commit.
Task 5: Staff page, reminders and deletion
Files: app/staff.py, app/jobs.py, tests/test_staff.py, tests/test_jobs.py
[ ] Write failing tests: test_staff_page_needs_login, test_release_resumes_assistant, test_reminder_sent_once, test_cancelled_booking_not_reminded, test_old_chat_text_deleted.
[ ] Implement a login-protected page listing handed-over chats, with reply and release. Free replies are blocked after 24 hours.
[ ] Implement a scheduled job that sends a template reminder 24 hours ahead, reading the current calendar time, and deletes chat text older than retention_days.
[ ] Run pytest; all pass. Commit.
Before the pilot
[ ] Set up the WhatsApp business account and number, and get the reminder template approved.
[ ] Complete the data protection checks in the design.
[ ] Record the baseline for the clinic’s main pain.
[ ] Run booking, rescheduling, cancelling and handover on a test number.