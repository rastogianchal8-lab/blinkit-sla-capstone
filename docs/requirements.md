# Requirements: Sub-10-Minute Compliance

## 1. Stakeholder grid

| Stakeholder | Interest | Influence | Quadrant | Action |
|---|---|---|---|---|
| Regional operations director | Cares a lot | Can change, approve or block | Manage Closely | Weekly review of findings with her |
| Dark-store managers | Cares a lot | Cannot change the work | Keep Informed | Share their cluster's weekly compliance |
| Finance team | Cares less | Can approve or block | Keep Satisfied | Share rider-cost impact before any request |
| Rider-fleet lead | Cares a lot | Can change, approve or block | Manage Closely | Agree which clusters and hours get extra riders; review weekly |
| Data team | Cares less | Can approve or block | Keep Satisfied | Confirm my KPI matches their official delivery-time numbers |
| Category team | Cares less | Cannot change the work | Monitor | Check in occasionally; share the category view once it exists |

Owners of official numbers: the data team owns delivery times, and the operations director owns the compliance figure. My KPI must match both.

## 2. Questions and playback

| Poor question | Why it is poor | Better question |
|---|---|---|
| Do you want a bar chart or a line chart? | It jumps to a design before we know the problem. | What decision will you make with this, and what do you need to see to make it? |
| Should it be real-time? | It assumes real-time is needed and only allows yes or no. | How often do you review this, and how quickly can you act on what you see? |
| Do you need every late order listed? | It assumes a long list helps, and only allows yes or no. | What would you like to know about late orders that you cannot see today? |

### Playback

The director asked me for a real-time dashboard showing every late order. After thinking about her answers, I believe what she really needs is to know which dark-store clusters are failing the 10-minute promise, and at which hours, so she can decide where to add riders. She checks this once a week and can't act every day, so real-time isn't necessary. I will build a weekly view of compliance for each cluster and hour band, compared with her 80% target.

## 3. Ask → Need → Build

| Ask | Need | Build |
|---|---|---|
| A real-time dashboard | Know within days which cluster to act on, because she reviews weekly | A weekly view of compliance by cluster and hour band |
| Every late order across all stores | See where lateness is concentrated, not a long list of orders | Ranked cells (cluster and hour band) with the worst three highlighted |
| One number for the whole city | Know whether each cluster and hour band meets the 80% target | Compliance by cluster, hour band and category against the 80% target |

**Need statement:** The regional operations director needs to see which clusters and hour bands miss the 10-minute promise every week so that she can decide where to add riders and where to hold back promotions.

## 4. KPI definition

| Field | Definition |
|---|---|
| Name | Sub-10-Minute Compliance |
| Definition | The share of delivered orders that arrive within 10 minutes. An order that takes exactly 10 minutes counts as on time. |
| Question answered | Which clusters and hour bands are meeting the 10-minute promise, and which are not? |
| Formula | Orders with delivery_minutes <= 10, divided by all delivered orders, times 100 (SUM(within_sla) * 100.0 / COUNT(delivery_minutes)) |
| Counted on | Delivered orders only. Cancelled orders have no delivery time and are excluded. |
| Date used | order_date |
| Cut by | City, cluster, hour band, category |
| Target | At least 80% in every cluster and every hour band |
| Deadline | End of the next quarter |
| Starting point | 79.01% overall (from the orders table, delivery_minutes <= 10) |
| Owner | Regional operations director |
| Source | orders table in blinkit_sla.db |

### Boundary note

The rule "within 10 minutes" can be read two ways. If an order that takes exactly 10 minutes counts as on time (delivery_minutes <= 10), overall compliance is 79.01%. If it does not count (delivery_minutes < 10), compliance is 57.75%. That is a gap of about 21 percentage points from one word in the rule, so the rule must be written down and agreed. This project uses <= 10.

## 5. Decision log

| Date | Decision | Roles agreed | Why it matters |
|---|---|---|---|
| 2026-11-26 | An order delivered in exactly 10 minutes counts as on time (delivery_minutes <= 10) | Regional operations director, data team | The rule changes overall compliance from 57.75% to 79.01%, so everyone must use the same one |
| 2026-11-26 | Compliance is reported weekly, by cluster and hour band, over delivered orders only | Regional operations director, rider-fleet lead | She reviews weekly and cannot act daily, and cancelled orders have no delivery time |

## 6. Out of scope

| Item | Reason |
|---|---|
| Real-time refresh | The director reviews weekly and cannot act on daily changes |
| Listing every late order | Too long to act on; she needs where lateness is concentrated |