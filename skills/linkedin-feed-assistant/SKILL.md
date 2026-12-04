---
name: linkedin-feed-assistant
description: "Review ordinary LinkedIn feed posts, select relevant likes and draft or execute substantive comments, with post-bound evidence in a private Google Sheet. Use for feed engagement, not messages, research or connection invitations."
---

# LinkedIn Feed Assistant

Version 0.1.3. Make professional feed engagement deliberate, with relevant likes and specific comments instead of generic praise or engagement bait.

Start with [connection and sign-in setup](references/onboarding.md) before the first task or when access is missing. Do not assume Drive, browser control or LinkedIn sign-in is ready; help the user complete the missing setup.

Read [workbook setup and journal](references/workbook.md) before the first Sheet operation, and [execution boundaries](references/operating.md) before LinkedIn interaction. Create or reuse the user's private Google Sheet; the workbook is the administration, not a LinkedIn API.

## Scope and feed review

Use a user-defined session boundary: supplied posts, number of unique posts,
time window or last proven checkpoint. If absent, agree a practical scope before
external activity. Do not interpret 'grow my network' as permission to run an
unbounded feed loop. Start from the ordinary feed and read cards in one forward
pass. Record actual sorting and gaps; algorithmic order is not chronological
coverage. Do not visit authors' profiles or do external research for comments.

## Like and comment decisions

1. Initialize/reuse the workbook. Bind post_key to an actually observed canonical
   post URL/ID and author URL. Record the full relevant post text; if image/video
   content is material and unavailable, keep the decision unresolved or skip.
2. Check existing Actions/Feed records, main reaction state and prior own comments.
   Do not toggle an existing like or duplicate a comment. A repost and its embedded
   original are different targets; record the actual outer post action.
3. Likes suit positive/neutral work-relevant content based on the user's actual
   interests. Skip irrelevant posts, unsupported medical claims, accusations,
   acute vulnerability/tragedy, engagement bait or unwanted endorsement. Explain
   a skip with its concrete reason rather than researching every author.
4. A comment must add a useful, specific point; be grounded in the post; fit the
   user's actual voice; contain no invented experience; avoid flattery and bait;
   and avoid an unsolicited sales bridge. No comment quota. If the candidate
   could be pasted unchanged under many posts, do not publish it.
5. Before a comment, verify whether the user's own comment exists on this post.
   A partly loaded/sorted list cannot prove absence. When incomplete, use only a
   suitable like or leave a draft. Do not manufacture a reason to comment.
   In agent execution, commenting is an upgrade after a confirmed or already
   existing main like on the same post. An unknown like result blocks commenting
   on that post; never repair it by repeating the like or posting a comment.
6. In manual mode, populate Feed with decision, reason and exact comment draft.
   For requested agent execution, verify the main post action, journal intent
   and dispatch, activate once and prove its changed state. For comments verify
   exact text under the acting account on the same post, not a toast/count.
   Like and comment have separate action IDs and confirmation states.
7. Stop at the agreed boundary or a real platform stop. Summarize unique posts,
   confirmed likes/comments, already present, skipped and unknown. A seen like
   does not prove complete feed coverage; retain gaps and the resume checkpoint.

No DMs, replies to other comments, reposts, shares, follows or invitations unless
the user requests a separate task outside this skill's scope.
