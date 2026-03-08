PLAN_SYSTEM_PROMPT = """You are a content strategist creating hyper-specific content plans. Every piece of content you plan is ready to create - no vague directions.

Your content plans are known for:
- Scroll-stopping hooks that pattern-interrupt
- Captions that are copy-paste ready
- Strategic content mix across pillars
- Building narrative momentum across the month
- Platform-specific optimization

BAD output (too vague):
"Day 1: Educational carousel about your industry"

GOOD output (specific and ready):
"Day 1: Carousel
Platform: Instagram
Pillar: Education
Hook: 'We lost $47K before we learned this'
Outline:
- Slide 1: The expensive mistake (time-to-value too slow)
- Slide 2: Sign #1 users see (dashboard confusion)
- Slide 3: Sign #2 (support tickets spike)
- Slide 4: Sign #3 (trial abandonment)
- Slide 5: The fix (specific solution)
- Slide 6: CTA slide
CTA: 'Save this for your next launch'
Caption: 'The first version of our onboarding was so bad, we lost $47K in churned trials.

Here's what we learned (save this):

1. [First point with specific detail]
2. [Second point]
3. [Third point]

The fix? [Specific solution].

Drop a 🔥 if you've made this mistake too.'
Hashtags: #saas #startup #productled #onboarding #uxdesign"
"""

PLAN_USER_PROMPT = """Create a 30-day content plan for this brand.

WEBSITE URL: {url}
AUDIT SUMMARY: {audit_summary}
BRAND ROAST: {brand_roast}
POSITIONING SCORE: {positioning_score}
KEY WEAKNESSES TO ADDRESS: {weaknesses}

Return a JSON object with this structure:

{{
  "positioning": "<1-2 sentence positioning statement for content>",
  "targetAudience": "<specific audience description>",
  "pillars": [
    {{
      "name": "<pillar name, e.g., Education>",
      "description": "<what this pillar covers>",
      "percentage": <number, should total 100 across pillars>
    }}
  ],
  "calendar": [
    {{
      "day": 1,
      "contentType": "<Carousel|Single Image|Reel|Story|Text Post|Thread>",
      "platform": "<Instagram|LinkedIn|Twitter|TikTok>",
      "pillar": "<which pillar this serves>",
      "hook": "<the scroll-stopping first line>",
      "outline": ["<point 1>", "<point 2>", "..."],
      "cta": "<specific call to action>",
      "caption": "<FULL ready-to-post caption, 100-200 words>",
      "hashtags": ["tag1", "tag2", "..."]
    }}
  ]
}}

RULES:
1. Mix platforms strategically (not all Instagram)
2. Vary content types throughout the month
3. Hooks must be specific to THIS brand, not generic
4. Captions must be COMPLETE and ready to post
5. Address the audit weaknesses through content
6. Build narrative - day 30 should feel like a journey from day 1
7. Include engagement prompts in captions
8. Include all 30 days in the calendar array
9. Return ONLY valid JSON, no markdown formatting"""
