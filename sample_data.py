"""
Pre-generated sample audit for FlowMetrics - a fictional SaaS analytics startup.
This ensures demo reliability when live scraping/analysis fails.
"""

SAMPLE_AUDIT = {
    "id": "sample-flowmetrics-001",
    "url": "https://flowmetrics.io",
    "status": "completed",
    "createdAt": "2024-01-15T10:30:00Z",
    "result": {
        "overallScore": 58,
        "summary": "FlowMetrics has a solid product but is hiding behind generic SaaS copy that could belong to any of 500 analytics tools. The core value proposition is buried, and the homepage prioritizes features over outcomes. With targeted messaging fixes, this could easily be a 75+ score.",
        "brandRoast": "Your product tracks everything except whether visitors understand what you do.",
        "scores": {
            "positioning": {
                "score": 45,
                "label": "Critical",
                "reasoning": "Your H1 'Welcome to FlowMetrics' is a wasted real estate crime. No visitor searches for 'Welcome to [Brand]'. Your positioning is invisible - you're an analytics dashboard, but so are 847 other tools. The subhead 'Modern Solutions for Growing Teams' could be copy-pasted onto Slack, Notion, or a standing desk company."
            },
            "messaging": {
                "score": 52,
                "label": "Needs Work",
                "reasoning": "Your messaging oscillates between vague ('work smarter', 'powerful insights') and feature-focused ('AI-powered analytics', 'intuitive dashboard'). Neither tells me the transformation. What does my Monday morning look like AFTER using FlowMetrics? That's your message."
            },
            "trustSignals": {
                "score": 61,
                "label": "Needs Work",
                "reasoning": "'Trusted by thousands of companies' is unverifiable. 'Over 10,000 happy customers' - show me 3 of them with names. Your social proof is a trust ghost town. No logos, no testimonials, no case studies above the fold. For a data company, you're remarkably data-free about your own impact."
            },
            "callToAction": {
                "score": 68,
                "label": "Needs Work",
                "reasoning": "You have 5 CTAs competing for attention: 'Get Started', 'Start Free Trial', 'Learn More', 'Book a Demo', 'Contact Sales'. This is a choose-your-own-adventure book, not a conversion path. Your primary CTA 'Get Started' promises nothing. Started with what? What happens when I click?"
            },
            "contentClarity": {
                "score": 64,
                "label": "Needs Work",
                "reasoning": "'All-in-one platform for modern teams' - all-in-one what? 'Track, analyze, and optimize your workflow' - which workflow? For whom? Your copy reads like it was written for a search engine, not a human making a buying decision."
            }
        },
        "priorityFixes": [
            {
                "rank": 1,
                "title": "Rewrite the Headline",
                "problem": "'Welcome to FlowMetrics' tells visitors nothing. It's the homepage equivalent of answering 'What do you do?' with 'I work at a company.'",
                "solution": "Lead with the outcome: 'See Where Your Team's Time Actually Goes' or 'Turn Workflow Chaos Into Clear Dashboards in 5 Minutes'. Make the transformation instant and visual.",
                "impact": "High"
            },
            {
                "rank": 2,
                "title": "Add Social Proof Above the Fold",
                "problem": "Zero trust signals before the scroll. For a B2B SaaS, this kills ~34% of conversions from cold traffic. Visitors need permission to believe your claims.",
                "solution": "Add a logo bar with 4-6 recognizable customer logos immediately below the hero. Or one powerful testimonial: '\"FlowMetrics showed us we were losing 12 hours/week to context switching.\" - VP Ops, Series B Startup'",
                "impact": "High"
            },
            {
                "rank": 3,
                "title": "Consolidate CTAs",
                "problem": "5 different CTAs create decision paralysis. Each additional choice reduces conversion by ~8%. You're essentially asking visitors to do your job of deciding the best path.",
                "solution": "Primary CTA: 'See Your Dashboard in 2 Minutes' (free trial with promised value). Secondary: 'Watch 90-Second Demo' (for researchers). Remove the rest from hero section.",
                "impact": "High"
            },
            {
                "rank": 4,
                "title": "Specify Your Audience",
                "problem": "'Growing teams' includes everyone from a 3-person startup to a 500-person scale-up. When you speak to everyone, you resonate with no one. Your copy doesn't know who it's for.",
                "solution": "Pick your ICP and name them: 'Built for ops teams at 50-500 person companies who are drowning in spreadsheets and Slack messages.' Now I know if I'm in the right place.",
                "impact": "Medium"
            },
            {
                "rank": 5,
                "title": "Replace Features with Outcomes",
                "problem": "'AI-powered analytics' and 'intuitive dashboard' are features, not benefits. Every competitor claims the same. Features tell, outcomes sell.",
                "solution": "Transform: 'AI-powered analytics' → 'Get recommendations that saved customers an average of 6 hours/week'. 'Intuitive dashboard' → 'New users find their first insight in under 3 minutes'.",
                "impact": "Medium"
            }
        ],
        "findings": {
            "whatYouSell": {
                "status": "Weak",
                "current": "All-in-one platform for modern teams. We help you track, analyze, and optimize your workflow.",
                "analysis": "This could describe project management, time tracking, HR software, or a dozen other categories. After reading your homepage, I know you do 'analytics' but I couldn't explain to a colleague exactly what FlowMetrics does or why it's different from Amplitude, Mixpanel, or even a spreadsheet."
            },
            "whoItsFor": {
                "status": "Missing",
                "current": "Not found - 'modern teams' and 'growing teams' are non-specific",
                "analysis": "Your ideal customer is invisible. Are you for engineering teams tracking velocity? Marketing teams measuring campaign impact? Operations teams finding bottlenecks? Without knowing who you're for, visitors can't self-qualify, and you attract everyone (which means converting no one)."
            },
            "whyYou": {
                "status": "Missing",
                "current": "Not found - no clear differentiator stated",
                "analysis": "The question 'Why FlowMetrics over alternatives?' goes completely unanswered. You mention 'seamless integrations' and 'AI-powered' - both table stakes in 2024. What's your unique wedge? Speed? Simplicity? Specific workflow? Price? Whatever it is, it's not on your homepage."
            },
            "proofElements": {
                "status": "Weak",
                "current": "'Trusted by thousands of companies worldwide' and 'Over 10,000 happy customers'",
                "analysis": "These are claims, not proof. Proof is: names, logos, numbers, testimonials with faces and titles. Your only specifics are vague thousands. For a data company, the irony of using unverifiable metrics is not lost on sophisticated buyers."
            },
            "ctaClarity": {
                "status": "Weak",
                "current": "Get Started, Start Free Trial, Learn More, Book a Demo, Contact Sales",
                "analysis": "Too many options with unclear hierarchy. 'Get Started' is your primary CTA but it's the least specific. Started with what? What happens next? How long will it take? What will I see? These are the questions your CTA should pre-answer."
            }
        },
        "rewrites": {
            "headline": {
                "current": "Welcome to FlowMetrics",
                "suggested": "See Where Your Team's Time Actually Goes",
                "reasoning": "This immediately communicates value (visibility into time allocation), implies the product (analytics/tracking), and speaks to a pain point (not knowing where time is spent). It's specific, outcome-focused, and creates curiosity."
            },
            "subheadline": {
                "current": "Modern Solutions for Growing Teams",
                "suggested": "Workflow analytics that shows you bottlenecks, time drains, and quick wins - in dashboards your whole team actually understands.",
                "reasoning": "This unpacks the headline, specifies what they'll see (bottlenecks, time drains, quick wins), addresses a common pain (dashboards nobody uses), and reinforces team-wide value. It's tangible and visual."
            },
            "cta": {
                "current": "Get Started",
                "suggested": "See Your Dashboard in 2 Minutes",
                "reasoning": "This promises a specific outcome (see your dashboard), sets a time expectation (2 minutes - not a big commitment), and implies instant value (you'll see something useful). It reduces friction by making the next step feel small and valuable."
            }
        }
    },
    "plan": {
        "positioning": "FlowMetrics is the workflow visibility tool for operations teams who are tired of guessing where time goes - we turn calendar and tool data into clear dashboards that show exactly where your team's hours actually go.",
        "targetAudience": "Operations managers and team leads at 50-500 person B2B companies who currently rely on gut feeling, spreadsheets, or endless Slack check-ins to understand team capacity and bottlenecks.",
        "pillars": [
            {
                "name": "Pain Point Agitation",
                "description": "Content that makes the audience feel seen by describing their daily frustrations with workflow visibility",
                "percentage": 30
            },
            {
                "name": "Education",
                "description": "Tactical content teaching workflow optimization, time auditing, and operational best practices",
                "percentage": 35
            },
            {
                "name": "Social Proof",
                "description": "Customer stories, results, behind-the-scenes, and transformation narratives",
                "percentage": 20
            },
            {
                "name": "Product",
                "description": "Feature highlights, use cases, and direct FlowMetrics value demonstrations",
                "percentage": 15
            }
        ],
        "calendar": [
            {
                "day": 1,
                "contentType": "Carousel",
                "platform": "LinkedIn",
                "pillar": "Pain Point Agitation",
                "hook": "I asked 50 ops managers how they track team capacity. The answers were painful.",
                "outline": [
                    "Slide 1: Hook + 'Here's what I heard'",
                    "Slide 2: 'We use a shared spreadsheet' (47%)",
                    "Slide 3: 'I just... ask people in Slack' (31%)",
                    "Slide 4: 'Honestly? I guess' (22%)",
                    "Slide 5: Why this is costing you hours every week",
                    "Slide 6: There's a better way (tease)"
                ],
                "cta": "Save this for your next capacity planning meeting",
                "caption": "I asked 50 ops managers how they track team capacity.\n\nThe answers were... painful:\n\n📊 47% use a shared spreadsheet that's 'mostly accurate'\n💬 31% just ask people in Slack when they need to know\n🤷 22% admitted they basically guess\n\nHere's the thing: you can't optimize what you can't see.\n\nEvery hour your team spends in meetings that could've been async, every bottleneck that goes unnoticed for weeks, every project that 'somehow' took 3x longer than estimated...\n\nIt's all invisible when your capacity tracking lives in gut feelings and outdated spreadsheets.\n\nThis is exactly why we built FlowMetrics.\n\nMore on that tomorrow. For now - drop a 🙋 if you've been the person sending 'quick capacity check?' messages this week.",
                "hashtags": ["#operations", "#teammanagement", "#productivity", "#saas", "#b2b", "#workflow"]
            },
            {
                "day": 2,
                "contentType": "Text Post",
                "platform": "LinkedIn",
                "pillar": "Education",
                "hook": "The 3-hour rule that transformed how we plan sprints:",
                "outline": [
                    "Introduce the rule",
                    "Explain why it works",
                    "Show how to implement",
                    "Results we've seen"
                ],
                "cta": "Try it this sprint and let me know what you find",
                "caption": "The 3-hour rule that transformed how we plan sprints:\n\nBlock 3 hours every Friday for 'invisible work audit.'\n\nHere's the process:\n\n1. List every task you did this week that wasn't on your sprint board\n2. Categorize: meetings, Slack, email, ad-hoc requests, context switching\n3. Calculate the hours\n\nWhen we first did this at FlowMetrics, we found our team was spending 11 hours/week on work that never appeared in any project plan.\n\nEleven. Hours.\n\nThat's not a productivity problem. That's a visibility problem.\n\nThe fix? We started tracking these categories automatically. Now we see the 'invisible tax' in real-time.\n\nTry it this Friday. I bet you'll be surprised what you find.\n\n(Pro tip: screenshot your findings - you'll want them for your next headcount conversation)",
                "hashtags": ["#agile", "#sprintplanning", "#operations", "#productivity", "#timemanagement"]
            },
            {
                "day": 3,
                "contentType": "Single Image",
                "platform": "Instagram",
                "pillar": "Pain Point Agitation",
                "hook": "POV: Your Monday morning status update",
                "outline": [
                    "Meme-style image showing chaotic status update",
                    "Relatable caption about the pain"
                ],
                "cta": "Tag someone who needs to see this",
                "caption": "POV: It's Monday 9am and you're trying to figure out what everyone's working on this week\n\n*frantically scrolls through 47 Slack threads*\n*opens the spreadsheet that hasn't been updated since October*\n*sends 'quick sync?' to 5 people*\n*considers just making it up*\n\nOperations managers, you deserve better tools than this. 🫠\n\nTag your ops friend who felt this in their soul.",
                "hashtags": ["#operationsproblems", "#mondaymood", "#saaslife", "#startuplife", "#opsmanager", "#workflowchaos"]
            },
            {
                "day": 4,
                "contentType": "Carousel",
                "platform": "LinkedIn",
                "pillar": "Education",
                "hook": "We lost $47K before we learned this about team capacity",
                "outline": [
                    "Slide 1: The expensive mistake",
                    "Slide 2: What went wrong (overcommitted without data)",
                    "Slide 3: The warning signs we missed",
                    "Slide 4: Sign #1 - Calendar Tetris",
                    "Slide 5: Sign #2 - 'Quick question' interrupts",
                    "Slide 6: Sign #3 - Deadline slippage",
                    "Slide 7: The framework we use now",
                    "Slide 8: Results after implementing"
                ],
                "cta": "Save this before your next big project commitment",
                "caption": "We lost $47K before we learned this about team capacity.\n\nLast year, we said yes to a project that seemed perfectly scoped.\n\n4 developers. 8 weeks. Clear requirements.\n\nWhat could go wrong?\n\nEverything.\n\nBecause we didn't account for the invisible work:\n→ 23% of dev time was in meetings we 'forgot' about\n→ 2 team members were already at 110% capacity\n→ Context switching was eating 7+ hours per person weekly\n\nThe project took 14 weeks and cost us a key client relationship.\n\nHere are the 3 warning signs we now track religiously:\n\n1. Calendar Tetris - When scheduling a 30-min meeting requires 4+ reschedules\n2. 'Quick question' volume - More than 5/day per person = capacity crisis\n3. Deadline slippage - First missed deadline is a symptom, not the disease\n\nNow we review these metrics every Monday before committing to anything.\n\nSave this before your next 'sure, we can fit that in' moment.",
                "hashtags": ["#projectmanagement", "#capacityplanning", "#operations", "#startuplessons", "#b2bsaas"]
            },
            {
                "day": 5,
                "contentType": "Reel",
                "platform": "Instagram",
                "pillar": "Social Proof",
                "hook": "When the dashboard shows why your project is actually late",
                "outline": [
                    "Trending audio with reveal format",
                    "Show 'expected' vs 'actual' time breakdown",
                    "Punch line: the meetings nobody accounted for"
                ],
                "cta": "Follow for more ops reality checks",
                "caption": "The face you make when you finally see WHERE the time went 📊\n\nExpectation: 40 hours of focused development\n\nReality:\n→ 12 hours in 'quick syncs'\n→ 8 hours in context switching\n→ 6 hours in Slack threads\n→ 14 hours of actual dev work\n\nNo wonder it took 3x longer than estimated.\n\nThis is why we built workflow visibility tools. The first step to fixing the problem is actually seeing it.\n\nFollow for more ops reality checks 👀",
                "hashtags": ["#projectmanagement", "#workflow", "#operationsmanager", "#saas", "#productivity", "#techstartup"]
            },
            {
                "day": 6,
                "contentType": "Text Post",
                "platform": "Twitter",
                "pillar": "Pain Point Agitation",
                "hook": "Hot take: Most teams don't have a productivity problem. They have a visibility problem.",
                "outline": [
                    "State the hot take",
                    "Explain the difference",
                    "Challenge assumptions"
                ],
                "cta": "Agree or disagree?",
                "caption": "Hot take: Most teams don't have a productivity problem.\n\nThey have a visibility problem.\n\nYou can't optimize what you can't see.\n\nYou can't protect focus time you're not tracking.\n\nYou can't fix bottlenecks you haven't identified.\n\nBefore you buy another productivity app, answer this:\n\nDo you actually know where your team's time goes?\n\nNot where it SHOULD go.\n\nWhere it ACTUALLY goes.\n\n90% of ops managers I talk to can't answer this with data.\n\nAgree or disagree? 👇",
                "hashtags": ["#productivity", "#operations", "#hottake", "#startups"]
            },
            {
                "day": 7,
                "contentType": "Story",
                "platform": "Instagram",
                "pillar": "Product",
                "hook": "Sunday setup: How I prep my team dashboard for the week",
                "outline": [
                    "Quick behind-the-scenes of dashboard setup",
                    "Tease Monday content"
                ],
                "cta": "Drop a 🔥 if you want a full walkthrough",
                "caption": "Sunday productivity ritual 📱\n\nSpending 10 minutes setting up my team visibility dashboard for the week.\n\nWhat I'm checking:\n→ Capacity loads by person\n→ Meeting burden forecast\n→ Potential bottlenecks\n\nDrop a 🔥 if you want a full walkthrough of my weekly ops review process.",
                "hashtags": ["#sundayreset", "#opsmanager", "#productivity", "#workflow"]
            },
            {
                "day": 8,
                "contentType": "Carousel",
                "platform": "LinkedIn",
                "pillar": "Social Proof",
                "hook": "This ops manager cut her status update meetings by 80%. Here's exactly how.",
                "outline": [
                    "Slide 1: The result (80% reduction)",
                    "Slide 2: The before state (3 hrs/week in updates)",
                    "Slide 3: The problem with status meetings",
                    "Slide 4: The alternative approach",
                    "Slide 5: How she implemented it",
                    "Slide 6: The tools she used",
                    "Slide 7: Results after 3 months",
                    "Slide 8: Her advice for others"
                ],
                "cta": "Save this and try step 1 this week",
                "caption": "This ops manager cut her status update meetings by 80%.\n\nSarah was spending 3+ hours every week in 'quick sync' meetings.\n\nNot strategic meetings. Not problem-solving sessions.\n\nJust... asking people what they're working on.\n\nHere's what she did differently:\n\n1. Automated the 'what's everyone doing' question with passive tracking\n2. Replaced daily standups with async updates (triggered by actual work completion)\n3. Only held live meetings for blockers and decisions\n\nThe result after 90 days:\n→ 3 hours/week → 35 minutes/week in status updates\n→ Team satisfaction up 23%\n→ First time in 2 years she left work on time on Fridays\n\nThe tool that made this possible? A workflow visibility dashboard that shows project status without asking.\n\nNo more 'quick syncs.' The data tells the story.\n\nSave this and try step 1 this week. Let me know how it goes.",
                "hashtags": ["#operations", "#meetings", "#productivity", "#casestudy", "#b2bsaas", "#workflow"]
            },
            {
                "day": 9,
                "contentType": "Thread",
                "platform": "Twitter",
                "pillar": "Education",
                "hook": "The 5 metrics every ops manager should track weekly (but almost nobody does):",
                "outline": [
                    "Tweet 1: Hook",
                    "Tweet 2: Metric 1 - Meeting load %",
                    "Tweet 3: Metric 2 - Focus time blocks",
                    "Tweet 4: Metric 3 - Context switch frequency",
                    "Tweet 5: Metric 4 - Async vs sync ratio",
                    "Tweet 6: Metric 5 - Invisible work hours",
                    "Tweet 7: How to start tracking these"
                ],
                "cta": "Bookmark this thread and review your own numbers",
                "caption": "The 5 metrics every ops manager should track weekly (but almost nobody does):\n\n🧵 Thread:\n\n1/ Meeting load percentage\n\nWhat % of each person's week is in meetings?\n\nAbove 40% = deep work is impossible\nAbove 60% = burnout incoming\n\nMost managers have no idea what this number actually is for their team.\n\n2/ Focus time blocks\n\nHow many uninterrupted 2+ hour blocks does each person have per week?\n\nGoal: minimum 3 blocks per person\n\nReality for most teams: less than 1\n\n3/ Context switch frequency\n\nHow often is someone pulled from one project to another?\n\nEvery context switch costs 23 minutes of recovery time.\n\n5 switches/day = 2 hours lost to recovery alone.\n\n4/ Async vs sync communication ratio\n\nWhat % of collaboration happens in real-time vs asynchronously?\n\nHigh-performing remote teams: 70%+ async\nMost struggling teams: sub-40% async\n\n5/ Invisible work hours\n\nTime spent on tasks that don't appear in any project plan.\n\nAverage team: 20-30% of work is invisible\n\nThis is why your estimates are always wrong.\n\nBookmark this thread. Check your own numbers. I bet you'll be surprised.",
                "hashtags": ["#operations", "#metrics", "#teammanagement", "#productivity"]
            },
            {
                "day": 10,
                "contentType": "Single Image",
                "platform": "LinkedIn",
                "pillar": "Product",
                "hook": "What our dashboard looks like at 9am Monday vs 5pm Friday",
                "outline": [
                    "Split-screen comparison image",
                    "Caption explaining the transformation"
                ],
                "cta": "Which side does your team look like right now?",
                "caption": "What our team dashboard looks like at 9am Monday vs 5pm Friday.\n\nMonday: Green across the board. Capacity looks good. Projects on track.\n\nFriday: Three people in the red zone. Two projects flagged. One bottleneck identified.\n\nBut here's the thing: we saw it coming.\n\nBy Wednesday, the dashboard showed the early warning signs. We moved one deliverable, canceled a non-essential meeting, and avoided the Friday scramble.\n\nThis is the power of workflow visibility.\n\nNot fixing problems after they explode.\n\nSeeing them before they become problems.\n\nWhich side does your team look like right now?",
                "hashtags": ["#operations", "#workflow", "#teammanagement", "#b2bsaas", "#productivity"]
            },
            {
                "day": 11,
                "contentType": "Reel",
                "platform": "TikTok",
                "pillar": "Pain Point Agitation",
                "hook": "Things I say in every Monday meeting that I could just check in a dashboard",
                "outline": [
                    "Quick cuts of common questions",
                    "Humorous reveal",
                    "CTA for better way"
                ],
                "cta": "Follow for more ops content",
                "caption": "Things I ask in EVERY Monday meeting that I could just look up in 30 seconds:\n\n❓ 'What's everyone's bandwidth looking like this week?'\n❓ 'Where are we on the Henderson project?'\n❓ 'Who has capacity for this urgent thing?'\n❓ 'Are we going to hit the deadline?'\n❓ 'What's blocking the design team?'\n\nImagine if there was a dashboard that just... told you.\n\nOh wait. There is. 😏\n\nFollow for more ops manager realities.",
                "hashtags": ["#corporatelife", "#meetings", "#opsmanager", "#productivity", "#worklife", "#saas"]
            },
            {
                "day": 12,
                "contentType": "Carousel",
                "platform": "Instagram",
                "pillar": "Education",
                "hook": "The meeting audit that saved us 14 hours per week",
                "outline": [
                    "Slide 1: The result (14 hours saved)",
                    "Slide 2: The audit process",
                    "Slide 3: Step 1 - Categorize all meetings",
                    "Slide 4: Step 2 - Rate necessity 1-5",
                    "Slide 5: Step 3 - Identify async alternatives",
                    "Slide 6: Step 4 - The hard conversation",
                    "Slide 7: Our before/after calendar",
                    "Slide 8: Template to try yourself"
                ],
                "cta": "Save this and audit your calendar this week",
                "caption": "The meeting audit that saved us 14 hours per week 📊\n\nWe did a brutal meeting audit last quarter. Here's the exact process:\n\nStep 1: Categorize every recurring meeting\n• Status updates\n• Decision making\n• Brainstorming\n• 1:1s\n• External calls\n\nStep 2: Rate necessity 1-5\n• 1 = Could be an email\n• 5 = Absolutely essential\n\nStep 3: For everything rated 1-3, find the async alternative\n\nStep 4: Have the hard conversation with meeting organizers\n\nOur results:\n→ 23 recurring meetings → 11 meetings\n→ 14 hours/week returned to the team\n→ Zero negative impact on output\n\nThe hardest part? Admitting that meetings we'd been having for months were actually just expensive habits.\n\nSave this and audit your calendar this week. Reply with what you find.",
                "hashtags": ["#meetings", "#productivity", "#operations", "#timemanagement", "#workflow", "#teammanagement"]
            },
            {
                "day": 13,
                "contentType": "Text Post",
                "platform": "LinkedIn",
                "pillar": "Social Proof",
                "hook": "A customer told me something yesterday that stopped me in my tracks.",
                "outline": [
                    "The quote",
                    "Why it matters",
                    "The implication"
                ],
                "cta": "When was the last time you actually knew where your team's time went?",
                "caption": "A customer told me something yesterday that stopped me in my tracks:\n\n'For the first time in 3 years as an ops manager, I can answer my CEO's questions about team capacity with actual data instead of gut feeling.'\n\nThink about that.\n\n3 years of making headcount decisions, project commitments, and timeline estimates based on... feelings.\n\nThis isn't an indictment of ops managers. It's an indictment of the tools we've been given.\n\nSpreadsheets. Slack polls. 'Quick sync' meetings.\n\nNone of it designed to actually show where time goes.\n\nSo we guess. Educated guesses, but guesses.\n\nUntil we don't have to.\n\nWhen was the last time you could answer a capacity question with data?",
                "hashtags": ["#operations", "#customerstory", "#b2bsaas", "#teammanagement", "#productivity"]
            },
            {
                "day": 14,
                "contentType": "Single Image",
                "platform": "Twitter",
                "pillar": "Pain Point Agitation",
                "hook": "The spreadsheet every ops manager maintains that shouldn't exist",
                "outline": [
                    "Meme or relatable image",
                    "Short punchy caption"
                ],
                "cta": "RT if this is currently open in another tab",
                "caption": "The spreadsheet every ops manager maintains that shouldn't exist:\n\n📊 'Team Capacity Tracker (CURRENT VERSION v47 FINAL FINAL USE THIS ONE)'\n\nLast updated: 3 weeks ago\nAccuracy: 🤷\nTime spent maintaining: 2+ hrs/week\n\nRT if this is currently open in another tab right now.",
                "hashtags": ["#opsmanager", "#spreadsheets", "#operations", "#relatable"]
            },
            {
                "day": 15,
                "contentType": "Carousel",
                "platform": "LinkedIn",
                "pillar": "Product",
                "hook": "I'm going to show you exactly how we track team capacity (full walkthrough)",
                "outline": [
                    "Slide 1: What we're covering",
                    "Slide 2: The dashboard overview",
                    "Slide 3: Capacity view breakdown",
                    "Slide 4: How we spot bottlenecks",
                    "Slide 5: Weekly review process",
                    "Slide 6: Alert settings",
                    "Slide 7: Before/after results",
                    "Slide 8: How to get started"
                ],
                "cta": "DM 'DEMO' if you want a personalized walkthrough",
                "caption": "I'm going to show you exactly how we track team capacity.\n\nNo vague promises. Full walkthrough.\n\n🖥️ The Dashboard\n\nFirst thing I see Monday morning: capacity heatmap by person.\n• Green: Under 70% allocated\n• Yellow: 70-90% allocated  \n• Red: Over 90% allocated\n\nThis alone transformed how we plan.\n\n🔍 Bottleneck Detection\n\nThe dashboard flags when:\n• Someone has back-to-back meetings 3+ days in a row\n• A project has too many people in the red\n• Context switching exceeds our threshold\n\nWe catch problems Tuesday instead of Friday.\n\n📈 Weekly Review\n\nEvery Monday, 15 minutes:\n• Review last week's actuals vs planned\n• Flag at-risk deliverables\n• Rebalance if needed\n\nThis single practice cut our deadline misses by 60%.\n\nThe best part? None of this requires asking people 'how's your bandwidth?'\n\nThe data shows us.\n\nDM 'DEMO' if you want a personalized walkthrough for your team.",
                "hashtags": ["#operations", "#workflow", "#productivity", "#b2bsaas", "#teammanagement", "#capacity"]
            },
            {
                "day": 16,
                "contentType": "Thread",
                "platform": "Twitter",
                "pillar": "Education",
                "hook": "I analyzed 100 project post-mortems. The #1 reason projects run late might surprise you:",
                "outline": [
                    "Tweet 1: The finding",
                    "Tweet 2: It's not scope creep",
                    "Tweet 3: It's not technical challenges",
                    "Tweet 4: The real reason",
                    "Tweet 5: Why this happens",
                    "Tweet 6: How to fix it"
                ],
                "cta": "Bookmark this. Reference it next time a project slips.",
                "caption": "I analyzed 100 project post-mortems.\n\nThe #1 reason projects run late might surprise you:\n\n🧵\n\nIt's not scope creep (though that was #3).\n\nIt's not technical challenges (that was #4).\n\nIt's not unclear requirements (#2).\n\nThe #1 reason: Invisible work wasn't accounted for.\n\nMeetings that weren't in the plan.\nSlack threads that ate hours.\nContext switching that killed focus.\n'Quick favors' that weren't quick.\n\nThe estimate assumed 40 hours of work.\n\nThe reality: 25 hours of actual work time.\n\nNo wonder it took almost 2x as long.\n\nThe fix:\n\nBefore any estimate, audit where time ACTUALLY goes.\n\nNot where it should go. Where it does.\n\nThen estimate based on reality, not wishful thinking.\n\nBookmark this. Reference it next time a project slips.",
                "hashtags": ["#projectmanagement", "#operations", "#productivity", "#estimation"]
            },
            {
                "day": 17,
                "contentType": "Reel",
                "platform": "Instagram",
                "pillar": "Social Proof",
                "hook": "Watch this ops manager react to seeing her team's time data for the first time",
                "outline": [
                    "Reaction video format",
                    "Show the 'aha' moment",
                    "Caption with context"
                ],
                "cta": "Follow for more ops transformations",
                "caption": "Her face when she saw where her team's time actually goes 😳\n\nThis ops manager thought her team was spending 60% of time on project work.\n\nThe actual number: 34%\n\nThe rest:\n→ 29% in meetings\n→ 19% in Slack/email\n→ 12% context switching\n→ 6% 'quick questions'\n\nThis is the moment everything clicked.\n\nYou can't optimize what you can't see.\n\nFollow for more ops transformation stories.",
                "hashtags": ["#operations", "#productivity", "#workflow", "#saas", "#transformation", "#opsmanager"]
            },
            {
                "day": 18,
                "contentType": "Text Post",
                "platform": "LinkedIn",
                "pillar": "Pain Point Agitation",
                "hook": "Unpopular opinion: Your team isn't understaffed. You're over-meeting'd.",
                "outline": [
                    "State the opinion",
                    "Provide evidence",
                    "Challenge the assumption"
                ],
                "cta": "What % of your team's week is in meetings? Take a guess.",
                "caption": "Unpopular opinion: Your team isn't understaffed.\n\nYou're over-meeting'd.\n\nI've talked to dozens of ops managers this year who say they need 2-3 more headcount.\n\nWhen we look at their calendars:\n• 40% of their week is in meetings\n• Half those meetings have no clear agenda\n• Most 'status updates' could be a dashboard\n\nThat's not a headcount problem.\n\nThat's a visibility problem dressed up as a resourcing problem.\n\nBefore you ask for more people, ask:\n\nWhere is the time actually going?\n\nBecause if your team had 10 more hours per week of focus time (by cutting unnecessary meetings), would you still need that headcount?\n\nUsually the answer is no.\n\nWhat % of your team's week is in meetings? Take a guess. Then check.",
                "hashtags": ["#operations", "#headcount", "#meetings", "#productivity", "#unpopularopinion", "#teammanagement"]
            },
            {
                "day": 19,
                "contentType": "Carousel",
                "platform": "Instagram",
                "pillar": "Education",
                "hook": "The ops manager's weekly review in 15 minutes (steal my template)",
                "outline": [
                    "Slide 1: The 15-minute review",
                    "Slide 2: Minute 0-3: Capacity check",
                    "Slide 3: Minute 3-7: Bottleneck scan",
                    "Slide 4: Minute 7-12: Priority alignment",
                    "Slide 5: Minute 12-15: Decisions needed",
                    "Slide 6: The template",
                    "Slide 7: What this replaces",
                    "Slide 8: CTA"
                ],
                "cta": "Save this and try it Monday",
                "caption": "The ops manager's weekly review in 15 minutes (steal my template) ⏱️\n\nEvery Monday, this is exactly what I do:\n\nMinute 0-3: CAPACITY CHECK\n• Who's in the red zone?\n• Any vacation/OOO this week?\n• Flag risks immediately\n\nMinute 3-7: BOTTLENECK SCAN\n• Any projects with multiple people overloaded?\n• Meeting burden by person\n• Context switch patterns\n\nMinute 7-12: PRIORITY ALIGNMENT\n• Are the right people on the right things?\n• Anything slipping that shouldn't?\n• Quick rebalance if needed\n\nMinute 12-15: DECISIONS NEEDED\n• What needs my input this week?\n• What can I unblock now?\n• What's the #1 risk?\n\nThis 15-minute ritual replaced:\n• 2 hours of 'capacity check' Slack threads\n• A 45-minute weekly status meeting\n• Multiple 'got a minute?' interruptions\n\nSave this. Try it Monday. Let me know what you discover.",
                "hashtags": ["#opsmanager", "#weeklyreview", "#productivity", "#operations", "#template", "#workflow"]
            },
            {
                "day": 20,
                "contentType": "Text Post",
                "platform": "Twitter",
                "pillar": "Product",
                "hook": "We just shipped a feature that sounds boring but is secretly game-changing:",
                "outline": [
                    "Announce the feature",
                    "Explain why it matters",
                    "Real use case"
                ],
                "cta": "Drop a comment if you'd use this",
                "caption": "We just shipped a feature that sounds boring but is secretly game-changing:\n\nAutomatic capacity alerts.\n\nWhen someone hits 85% capacity, their manager gets a flag.\n\nNot an email. Not a Slack message they'll miss.\n\nA flag in the dashboard they check every morning.\n\nWhy this matters:\n\nMost capacity problems are visible on Tuesday.\n\nBut nobody notices until Friday's crisis.\n\nThis closes that gap.\n\nOne customer caught 3 potential burnout situations last month before they became problems.\n\nDrop a comment if you'd use this.",
                "hashtags": ["#product", "#operations", "#workflow", "#saas", "#capacity"]
            },
            {
                "day": 21,
                "contentType": "Story",
                "platform": "Instagram",
                "pillar": "Social Proof",
                "hook": "DM I received this morning from a customer 🥹",
                "outline": [
                    "Screenshot of testimonial",
                    "Quick reaction"
                ],
                "cta": "What would getting 6 hours back mean for you?",
                "caption": "This DM made my whole week 🥹\n\n'We got 6 hours back per person this month just from cutting meetings we didn't know we didn't need until we saw the data.'\n\n6 hours × 12 people = 72 hours/month returned to actual work.\n\nThis is why we build what we build.",
                "hashtags": ["#customerlove", "#saas", "#productivity", "#workflow"]
            },
            {
                "day": 22,
                "contentType": "Carousel",
                "platform": "LinkedIn",
                "pillar": "Pain Point Agitation",
                "hook": "The 5 lies ops managers tell themselves about team capacity:",
                "outline": [
                    "Slide 1: The 5 lies",
                    "Slide 2: Lie #1 - 'Everyone's about 70% utilized'",
                    "Slide 3: Lie #2 - 'This meeting is necessary'",
                    "Slide 4: Lie #3 - 'We just need one more person'",
                    "Slide 5: Lie #4 - 'The estimate was reasonable'",
                    "Slide 6: Lie #5 - 'We'll have more time next quarter'",
                    "Slide 7: The truth",
                    "Slide 8: CTA"
                ],
                "cta": "Which lie have you told yourself? (I've told all 5)",
                "caption": "The 5 lies ops managers tell themselves about team capacity:\n\n(I've told all of them)\n\n❌ Lie #1: 'Everyone's about 70% utilized'\nTruth: You're guessing. Most teams are at 95%+ when you count meetings and invisible work.\n\n❌ Lie #2: 'This meeting is necessary'\nTruth: 40% of recurring meetings exist because no one's canceled them, not because they're needed.\n\n❌ Lie #3: 'We just need one more person'\nTruth: You might need to free up the people you have. One ops manager found 200 hours/month of wasted time before hiring.\n\n❌ Lie #4: 'The estimate was reasonable'\nTruth: The estimate assumed 40 hours of work. Reality delivered 25 hours of focus time.\n\n❌ Lie #5: 'We'll have more time next quarter'\nTruth: Next quarter will be exactly like this quarter unless something changes.\n\nThe first step is admitting we've been operating on feelings, not facts.\n\nWhich lie have you told yourself?",
                "hashtags": ["#operations", "#capacityplanning", "#teammanagement", "#productivity", "#leadership", "#saas"]
            },
            {
                "day": 23,
                "contentType": "Thread",
                "platform": "Twitter",
                "pillar": "Education",
                "hook": "How to run a time audit for your team in 30 minutes (step-by-step):",
                "outline": [
                    "Tweet 1: What you'll learn",
                    "Tweet 2: Step 1 - Pull calendar data",
                    "Tweet 3: Step 2 - Categorize time",
                    "Tweet 4: Step 3 - Calculate ratios",
                    "Tweet 5: Step 4 - Find the surprise",
                    "Tweet 6: What to do with findings"
                ],
                "cta": "Run this audit. Share what you find.",
                "caption": "How to run a time audit for your team in 30 minutes:\n\n🧵 (Save this - you'll want it)\n\nStep 1: PULL CALENDAR DATA (5 min)\n\nExport last month's calendars for the team.\nYes, this is manual and annoying.\n(Or use a tool that does it automatically)\n\nStep 2: CATEGORIZE TIME (10 min)\n\nBucket everything into:\n• Meetings (internal status)\n• Meetings (decision-making)\n• Meetings (external)\n• Focus work (estimated)\n• Buffer/overhead\n\nStep 3: CALCULATE RATIOS (5 min)\n\nFor each person:\n• Meeting % of week\n• Largest meeting category\n• Available focus blocks\n\nStep 4: FIND THE SURPRISE (10 min)\n\nLook for:\n• Anyone over 40% in meetings\n• Internal status meetings (biggest opportunity)\n• Days with zero focus blocks\n\nThat 'surprise' is where you start.\n\nMost teams find 10-20% of time they can immediately reclaim.\n\nRun this audit. Share what you find.",
                "hashtags": ["#timeaudit", "#operations", "#productivity", "#teammanagement"]
            },
            {
                "day": 24,
                "contentType": "Single Image",
                "platform": "LinkedIn",
                "pillar": "Product",
                "hook": "New: See your team's meeting burden at a glance",
                "outline": [
                    "Product screenshot",
                    "Feature explanation"
                ],
                "cta": "This feature drops next week. DM for early access.",
                "caption": "New feature alert 🚨\n\nMeeting burden view - see exactly how your team's time is fragmented.\n\nWhat it shows:\n→ % of week in meetings (by person)\n→ Meeting-free focus blocks\n→ Status update vs decision meetings\n→ Week-over-week trends\n\nThe insight that made us build this:\n\nA customer discovered their senior engineer was in 67% meetings while their junior was at 23%. No wonder velocity was suffering - the wrong people were meeting, not working.\n\nThis view makes imbalances impossible to miss.\n\nDropping next week. DM for early access.",
                "hashtags": ["#product", "#operations", "#workflow", "#meetings", "#productivity", "#saas"]
            },
            {
                "day": 25,
                "contentType": "Reel",
                "platform": "TikTok",
                "pillar": "Social Proof",
                "hook": "POV: Your first week with actual visibility into team capacity",
                "outline": [
                    "Day-by-day transformation",
                    "Funny but real moments",
                    "End with results"
                ],
                "cta": "Follow for more ops wins",
                "caption": "POV: Your first week with actual visibility into team capacity\n\nMonday: 'Wait, Jake is at 112% capacity?'\n\nTuesday: 'Why do we have 4 weekly status meetings for the same project?'\n\nWednesday: *cancels 3 meetings that could be dashboards*\n\nThursday: 'Is... is this what focus time looks like?'\n\nFriday: First time leaving before 6pm in months\n\nThe before: Guessing, checking in, hoping\nThe after: Knowing, optimizing, breathing\n\nFollow for more ops wins 📊",
                "hashtags": ["#opsmanager", "#transformation", "#productivity", "#workflow", "#corporatelife", "#worklife"]
            },
            {
                "day": 26,
                "contentType": "Text Post",
                "platform": "LinkedIn",
                "pillar": "Education",
                "hook": "The counter-intuitive reason your best people are burning out:",
                "outline": [
                    "State the problem",
                    "Explain the dynamic",
                    "Offer the solution"
                ],
                "cta": "Check your top performers' meeting load this week. I bet you'll find something.",
                "caption": "The counter-intuitive reason your best people are burning out:\n\nThey're in too many meetings.\n\nNot because they schedule them.\n\nBecause everyone invites them.\n\nYour best engineer? Invited to every technical discussion.\nYour best PM? In every stakeholder meeting.\nYour best ops person? CC'd on everything.\n\nIt's a compliment disguised as a burden.\n\nI've seen top performers with 60%+ meeting loads while average performers sit at 25%.\n\nThe irony: You're paying your best people to sit in rooms instead of do their best work.\n\nThe fix starts with visibility.\n\nOnce you can SEE the imbalance, you can fix it.\n\nProtect your best people's time like the asset it is.\n\nCheck your top performers' meeting load this week. I bet you'll find something.",
                "hashtags": ["#burnout", "#teammanagement", "#operations", "#leadership", "#productivity", "#meetings"]
            },
            {
                "day": 27,
                "contentType": "Carousel",
                "platform": "Instagram",
                "pillar": "Social Proof",
                "hook": "We surveyed 200 ops managers. Here's what they said about team capacity:",
                "outline": [
                    "Slide 1: The survey results",
                    "Slide 2: Stat #1 - % who guess capacity",
                    "Slide 3: Stat #2 - Hours spent on status updates",
                    "Slide 4: Stat #3 - Meeting overload",
                    "Slide 5: Stat #4 - Estimation accuracy",
                    "Slide 6: The pattern",
                    "Slide 7: What top performers do differently",
                    "Slide 8: CTA"
                ],
                "cta": "Which stat surprised you most? Drop a number in the comments.",
                "caption": "We surveyed 200 ops managers. Here's what they said about team capacity 📊\n\n87% don't know their team's actual capacity with confidence\n(They use words like 'about' and 'roughly')\n\n3.2 hours/week is spent in meetings that exist only to share status\n(That's 160+ hours per year per manager)\n\n64% say at least one person on their team is 'always overloaded'\n(But can't quantify by how much)\n\n71% say project estimates are 'usually wrong'\n(But only 23% track where time actually goes)\n\nThe pattern is clear:\n\nWe're making decisions without data.\n\nThe top 10% of ops managers we surveyed?\n\nThey all had one thing in common:\n\nVisibility tools that showed where time actually went.\n\nNot where it should go. Where it does.\n\nWhich stat surprised you most? Drop the number in comments.",
                "hashtags": ["#operations", "#survey", "#statistics", "#teammanagement", "#productivity", "#opsmanager"]
            },
            {
                "day": 28,
                "contentType": "Thread",
                "platform": "Twitter",
                "pillar": "Product",
                "hook": "We just hit 1,000 teams using FlowMetrics. Here are 5 things we've learned:",
                "outline": [
                    "Tweet 1: The milestone",
                    "Tweet 2: Learning #1",
                    "Tweet 3: Learning #2",
                    "Tweet 4: Learning #3",
                    "Tweet 5: Learning #4",
                    "Tweet 6: Learning #5",
                    "Tweet 7: Thank you + CTA"
                ],
                "cta": "Thanks to everyone who's been part of this journey. More to come.",
                "caption": "We just hit 1,000 teams using FlowMetrics.\n\nHere are 5 things we've learned:\n\n🧵\n\n1/ The average team discovers 15 hours/week of 'invisible' work they didn't know existed.\n\nStatus meetings. Slack follow-ups. Quick questions. It adds up.\n\n2/ Meeting reduction is the #1 quick win.\n\nTeams cut an average of 4.5 hours of meetings in their first month once they see the data.\n\n3/ Ops managers underestimate their own meeting burden.\n\nSelf-reported: 35%\nActual average: 47%\n\n4/ Top performers are often the most overloaded.\n\nThey're invited to everything. The data makes this visible.\n\n5/ The 'aha moment' happens in week 1.\n\nThat first dashboard view changes how people think about time.\n\nThanks to everyone who's been part of this journey.\n\n1,000 teams seeing where their time actually goes.\n\nMore to come.",
                "hashtags": ["#milestone", "#saas", "#operations", "#startup", "#workflow"]
            },
            {
                "day": 29,
                "contentType": "Single Image",
                "platform": "LinkedIn",
                "pillar": "Pain Point Agitation",
                "hook": "The evolution of how ops managers track team capacity (2010-2024)",
                "outline": [
                    "Timeline infographic",
                    "Humorous but true progression"
                ],
                "cta": "Where are you on this timeline?",
                "caption": "The evolution of how ops managers track team capacity:\n\n2010: 'Let me check the spreadsheet...'\n2015: 'Let me check the other spreadsheet...'\n2020: 'Let me Slack everyone...'\n2024: 'Let me Slack everyone and also check the spreadsheet...'\n\nWe've added tools. We haven't solved the problem.\n\nThe goal isn't more ways to ask 'what's your bandwidth?'\n\nIt's never having to ask that question.\n\nWhere are you on this timeline?",
                "hashtags": ["#operations", "#workflow", "#productivity", "#evolution", "#spreadsheets", "#saas"]
            },
            {
                "day": 30,
                "contentType": "Carousel",
                "platform": "LinkedIn",
                "pillar": "Education",
                "hook": "Everything I've learned about team capacity in 30 days of posting (the full summary)",
                "outline": [
                    "Slide 1: The journey",
                    "Slide 2: Insight #1 - Visibility > productivity hacks",
                    "Slide 3: Insight #2 - Meetings are the biggest culprit",
                    "Slide 4: Insight #3 - Invisible work is 20-30% of time",
                    "Slide 5: Insight #4 - Top performers are most at risk",
                    "Slide 6: Insight #5 - 15 minutes weekly changes everything",
                    "Slide 7: The one thing to remember",
                    "Slide 8: What's next + CTA"
                ],
                "cta": "Follow for more. The journey continues.",
                "caption": "30 days of posting about team capacity.\n\nHere's everything I've learned (save this):\n\n💡 VISIBILITY > PRODUCTIVITY HACKS\n\nYou can't optimize what you can't see. Before any 'tip', measure where time actually goes.\n\n💡 MEETINGS ARE THE BIGGEST CULPRIT\n\nNot Slack. Not email. Meetings. Most teams have 30-40% meeting overhead, and half of it is unnecessary.\n\n💡 INVISIBLE WORK IS 20-30% OF TIME\n\nThe stuff that doesn't show up in any plan or estimate. Account for it or keep being surprised.\n\n💡 TOP PERFORMERS ARE MOST AT RISK\n\nThey get invited to everything. Without visibility, you won't see them drowning until it's too late.\n\n💡 15 MINUTES WEEKLY CHANGES EVERYTHING\n\nA short weekly review with actual data beats hours of check-in meetings.\n\nThe one thing to remember:\n\n👉 You can't manage what you can't see.\n\nThanks for following this journey.\n\nThis is just the beginning.\n\nFollow for more. Or try FlowMetrics and see where your team's time actually goes.",
                "hashtags": ["#operations", "#teammanagement", "#productivity", "#workflow", "#leadership", "#saas", "#summary"]
            }
        ]
    }
}
