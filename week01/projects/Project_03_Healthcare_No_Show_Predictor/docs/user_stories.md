# Front Desk Dashboard User Stories

1. **High-Risk Alerts:** As a front desk agent, I want to see a bright red 'HIGH RISK' flag next to patients who haven't confirmed via SMS and have missed past appointments, so I can manually call them 24 hours prior.
2. **Double Booking:** As a clinic manager, I want the system to automatically allow double-booking for slots where the original patient is flagged as 'HIGH RISK', so we can maintain 100% capacity utilization.
3. **SMS Trigger Status:** As a receptionist, I want to click a 'Resend SMS' button directly from the daily schedule view for unconfirmed patients, so I can try to convert their status from HIGH to LOW risk quickly.

## Bonus: Future ML Features
1. **Weather Conditions on Appointment Day:** E.g., Heavy rain or snow heavily influences no-show rates.
2. **Wait Time Since Booking:** The number of days between when the appointment was scheduled and the actual appointment date (longer wait = higher no-show probability).