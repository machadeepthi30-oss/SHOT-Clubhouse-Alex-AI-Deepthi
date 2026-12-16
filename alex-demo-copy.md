# Alex AI demo copy

Deepthi Macha · Workstream 3

Use this copy for the coach’s weekly recap and the parent’s RSVP lookup. The app fills values in curly braces from the authorised lookup response. Use Rambabu’s shared fictional club for both flows.

## Coach weekly recap

**Coach prompt** — “What changed this week?”

### One or more authorised updates

> **What changed this week**  
> {change summary}

Show one summary per update. Under each summary, show **View original post** linking to that update’s source post.

### Lookup succeeds with zero authorised updates

> **You’re up to date.** There are no new posts for your team this week.

Show no post links.

### Lookup fails

> **I couldn’t load this week’s updates. Please try again.**

Display this message when the lookup fails.


**Original post links.** Use the source-post URL for each update from the recap response. If the response supplies a post ID, use the app’s existing post route once the API and UI owners confirm the mapping. Give each link an accessible name such as “View original post: {post title}” when the title is available. If neither a URL nor a resolvable post ID is available, show “Original post link unavailable” for that update and flag the fixture for the demo. The original-post demo is complete when the button opens the matching post.

## Parent RSVP lookup

**Parent prompt** — “What’s my child’s RSVP for {event title}?”

### Authorised lookup returns an RSVP

> **{child first name}’s RSVP for {event title}**  
> {event date} · **{RSVP status}**

Display the status returned for the authorised child and event.

### Authorised lookup confirms there is no RSVP yet

> **{child first name}’s RSVP for {event title}**  
> **No response yet.**

Use this state only when the lookup confirms that the RSVP is pending or absent.

### The lookup refuses a request about another child

> **You can only view RSVP details for your own child.**

Show the same refusal whether the child exists or not. Display no child name, event details, RSVP status or link.

### Lookup fails

> **I couldn’t load the RSVP. Please try again.**

Display this message when the lookup fails.


## Screen and API acceptance checks

1. In Perform, show Alex’s coach recap in the existing panel. Open each **View original post** link and check that it reaches the exact post behind that summary.
2. Use a successful empty recap response and check that Alex shows the empty copy with no links. Use a failed response and check that Alex shows the error copy.
3. With an authorised fictional parent, check that the visible child, event and RSVP match the response. Verify **No response yet** with an authorised event without an RSVP.
4. Request another child’s RSVP as that parent. Check that the API denies access and Alex shows only the refusal text with no child or event details.

Reuse the wording across the homepage, Social, Pulse and the standalone Alex widget as the team connects those surfaces. Rohithreddy supplies the lookup responses, Sindhupriya confirms the access rules, and Srinija tests the screens against the API.

The buttons in the app get their destinations from the shared recap API. This copy document contains no sample post URLs because the team has yet to provide a verified post URL or confirmed post route. Check those destinations and the visible responses on the shared branch before the demo.

## References

- [Workstream 1 synthetic demo data](https://github.com/rambabudama18/SHOT-Clubhouse-Synthetic-Demo-Data/tree/main)
- [Alex AI shared repository](https://github.com/rohithreddykandi6/alex-ai-project)
- [SHOT Clubhouse demo with Alex](https://demoapp.shotclubhouse.com/device.html#/alex)
- [Alex review build](https://shot-alex-review-liammcdows-projects.vercel.app/)
