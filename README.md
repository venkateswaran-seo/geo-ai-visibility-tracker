# GEO AI Visibility Tracker

Framework to track brand visibility across AI answer engines including ChatGPT, Gemini, Perplexity and Claude.

## Problem

Traditional rank tracking only shows Google blue-link positions. Brands now need to know if AI answers mention them, recommend competitors, or cite their pages as sources.

## What This Tracker Measures

- Brand mentioned: Yes / No
- Mention position in AI answer
- Competitors mentioned
- Citation source URL
- Sentiment: positive, neutral, negative
- Prompt category: commercial, comparison, informational, local

## Method

1. Build fixed prompt list by intent: best, vs, price, near me, how to choose
2. Check same prompts across ChatGPT, Gemini, Perplexity and Claude
3. Record mention, position, competitors and citations in a sheet
4. Calculate AI visibility score: mentioned prompts / total prompts x 100
5. Compare baseline vs after GEO implementation at 14 and 28 days

## GEO Actions Tracked

- Answer-first content blocks
- FAQ and comparison tables
- JSON-LD schema and entity signals
- llms.txt
- Third-party citations and reviews
- Internal linking from blogs to product pages

## Tech Stack

Python | Google Sheets | Gemini API | Manual AI engine checking

## Safety Note

No API keys or client data are included. Manual tracking works with free AI versions. API automation is optional.

## Author

Venkateswaran C - SEO Specialist  
LinkedIn: https://www.linkedin.com/in/venkates-waran-seo
