---
title: How I tested a 182-page website built with an AI agent
description: A case study of the appliance repair site I built with Claude Code, and the automated checks that decide what goes live.
date: 2026-12-31
excerpt: I built an appliance repair site this year with an AI coding agent. These are the checks that decide what goes live, and three of them worth copying.
tags:
  - Case study
  - Playwright
  - AI-assisted testing
---

Universal Appliances Repair is an appliance repair service in Orange County, California. I built its website, [fixappliancesfast.com](https://fixappliancesfast.com/), and it's one of the client sites on my [projects page](/en/projects/#universal-appliances-repair--client-website).

From the outside it's a simple site: static HTML, no framework, hosted on GitHub Pages. The first commit is from April 2026. By the end of December the site had 182 pages, including 82 articles and pages for the brands and most of the cities the business covers.

I built it with an AI coding agent, Claude Code. In the project's first repository, 816 of 1,242 commits name Claude as co-author. I approve some changes myself. Others are approved automatically once every check passes.

That changes the job of testing. One recent pull request changed 65 articles at once ([this Sub-Zero guide](https://fixappliancesfast.com/articles/article-sub-zero-not-cooling-orange-county.html) is one of them), and nobody reviews that well by eye. The checks have to catch what a tired reviewer would miss.

## What runs on every pull request

Three sets of checks run on every pull request. They run again after the merge, and the site only deploys if they pass.

- **Static checks.** Small Node scripts read the HTML without opening a browser. They look for broken internal links, missing anchors, invalid structured data and facts that disagree between pages. Every phone link for the business has to use the same number, for example, and every review count in the structured data has to match.
- **Screenshots.** Almost every page is opened in Chromium and captured in full. The script doesn't compare pictures. It proves that the page loads and can be captured.
- **Browser tests.** A Playwright suite clicks through menus, forms, filters and FAQs at desktop and phone widths.

The browser suite started on May 7 with 123 tests. At the end of December it had 3,738. If Playwright is new to you, my [free Playwright course](/en/course/) starts from the beginning.

Nobody wrote 3,738 separate cases. Most of them come from loops. The suite reads the list of city pages from the folder, for example, so a new city page gets the full set of tests the day it's added.

## Three checks worth copying

### A test that can't send a real request

The contact form goes to the business. A careless test would send it a fake customer.

So every test that submits the form intercepts the request before it leaves the browser. That was only a convention at first, and conventions get forgotten, by people and by agents. Now another script reads the test file itself and fails the build if a test submits the form without intercepting the request first.

### A success message that stopped working

In May, the contact page got code that showed a success or an error message after someone sent a request. In June, a clean-up of shared scripts took that code out with it. Requests still went out, but the browser then left for the form provider's own page. No test noticed.

It was found in August, by running the form with the request intercepted. The fix came with tests for a successful send, a rejected one, a lost connection and where the keyboard focus lands. The fix had a bug of its own: after "Send another request", the button stayed disabled. There's now a test that sends a second request.

The lesson is an old one. The message worked when it was written, and nothing was checking that it kept working.

### A contrast check that proves it can fail

One test measures text contrast against the WCAG AA limits on six sample pages. At first it only ran at desktop width. In August it got a second run at 375 pixels, the width of a phone.

The phone run showed that the check itself was wrong. On a table that scrolls sideways, it was measuring the background behind the table. White text on dark brown was scored as white on white, and seven other cells passed for the wrong reason.

After that fix, the check got a test of its own. It makes the footer text of a page too faint on purpose and expects to catch it. If somebody removes the phone width from the settings, that test fails too.

A check that has never failed hasn't proved much.

## Rules that only get stricter

Several checks arrived after the site already broke them. Those started with a list of known exceptions, and the rule is that the list only shrinks. A new problem fails the build. For the accessibility scan, so does an old exception that has been fixed but is still on the list.

That makes it possible to add a strict rule to a live site without stopping everything else to clean up first.

## What the checks don't cover

The browser tests run in Chromium only. They don't cover Safari, Firefox, a real phone or a screen reader.

Passing tests also don't prove that repair advice is correct. Some changes get a separate AI review, which scores sample pages, lists problems and records what it couldn't verify. That helps, but it doesn't replace a technician. A technician checks the repair articles too. Not all of them have been checked yet, and that work is still going on.

## What I'd take to the next project

1. When a mistake gets through, add a check for it, not only a fix.
2. Make each check fail once on purpose before you trust it.
3. When a fact repeats across pages, like a phone number, let a script compare every copy.
4. Write down what wasn't tested.

None of this needs a big team or an expensive tool. It's Node, Playwright and GitHub Actions.

If you have a site that changes faster than anyone can check it, [write to me](mailto:rufat@rufatmalikov.com) or find me on [LinkedIn](https://www.linkedin.com/in/rufat-malikov-295aab22).
