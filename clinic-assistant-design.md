Clinic WhatsApp assistant: pilot design
Draft for review · 30 December 2026
Why
Give one pilot clinic a front-desk assistant on WhatsApp, so patients can sort out routine matters in chat and staff can focus on the people in front of them. The main pain to solve still needs confirming with the clinic.
What it does
Patients can book, reschedule or cancel an appointment, ask about hours, location, services and prices, and receive reminders.
Staff can see the day’s bookings in a calendar or sheet and take over any chat. While a person has the chat, the assistant stays quiet until it is handed back.
Out of scope
• Diagnosis, medical advice or triage
• Payments
• Medical records and test results
• Self-serve setup for other clinics
Safety rules
• Clinical questions go to a named person at the clinic. Outside working hours, the patient is told when to expect a reply.
• A message suggesting an emergency gets an immediate, fixed reply telling the patient to call or go to the nearest emergency facility, and alerts staff.
• Prices, hours and services come only from information the clinic has approved. If the answer isn’t there, the assistant hands over.
• A booking is confirmed to the patient only after it is saved in the calendar.
Privacy and WhatsApp rules
• Collect only name, phone number and appointment details, after telling the patient how they are used and getting consent.
• Chats may still contain health details, so limit who can read them and set a deletion period with the clinic.
• If the clinic is in Kenya, check duties under the Data Protection Act, including registration with the ODPC and sending data outside the country.
• Use the official WhatsApp Business Platform. Messages sent more than 24 hours after the patient’s last message, such as most reminders, need approved templates.
• Keep the assistant limited to clinic tasks, as Meta restricts general-purpose AI chatbots.
Approaches
Approach	Gain	Cost
No-code bot builder	Fastest to launch	Less control over handover, data and booking logic
Small custom service (proposed)	Full control of rules and data, can grow to more clinics	More to build and maintain
Menu-only bot	Very predictable	Awkward when patients type freely
Proposed build
A small web service receives WhatsApp messages. An AI model reads what the patient wants and can only act through a few fixed functions: check free slots, book, reschedule, cancel, look up clinic information and hand over. Google Calendar holds the bookings, and a small database holds consent and chat state. The choice of language, hosting and staff inbox is left to the build plan.
Pilot is working when
• Booking, rescheduling and cancelling work end to end without double bookings
• Every test emergency and clinical question reaches a person
• The clinic sees an improvement in its main pain, measured against a baseline taken before launch
To confirm with the clinic
• Which problem matters most: missed appointments, repeat questions or slow booking?
• How are appointments recorded today?
• Who answers handovers, and how quickly?
• Which languages do patients write in?