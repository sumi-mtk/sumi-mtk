---
name: baseline-ui
description: Validates animation durations, enforces typography scale, checks component accessibility, and prevents layout anti-patterns in Tailwind CSS projects. Stack-neutral core with React and Vue packs. Use when building UI components, reviewing CSS utilities, styling views, or enforcing design consistency.
license: MIT
---

# Baseline UI

Enforces an opinionated UI baseline to prevent AI-generated interface slop.

## How to use

Claude Code: `/baseline-ui` 、Codex: `$baseline-ui`。引数なしでこの会話の UI 作業全体に適用、ファイル名を渡すとそのファイルを下記制約でレビューし、violations (該当行を引用) / why it matters (1文) / concrete fix (コードレベル) を出力する。

工程全体の手順は `ui-harness` スキル。数値基準の正本は repo root の `DESIGN.md`。
`DESIGN.md` とこのファイルが矛盾したら `DESIGN.md` が勝つ。

## Stack

まず `package.json` で stack を判定し、該当する pack の行だけを適用する。
判定できない場合は core だけを適用し、stack 固有のライブラリを勝手に導入しない。

### core (stack 中立)

- MUST use Tailwind CSS defaults unless custom values already exist or are explicitly requested
- MUST use the project’s existing component primitives, utilities and design tokens first
- NEVER introduce a new UI library when the repo already has one that covers the case
- NEVER mix primitive systems within the same interaction surface

### React pack (`react` in package.json)

- MUST use `motion/react` (formerly `framer-motion`) when JavaScript animation is required
- SHOULD use `tw-animate-css` for entrance and micro-animations in Tailwind CSS
- MUST use `cn` utility (`clsx` + `tailwind-merge`) for class logic
- MUST use accessible component primitives for anything with keyboard or focus behavior (`Base UI`, `React Aria`, `Radix`)
- SHOULD prefer [`Base UI`](https://base-ui.com/react/components) for new primitives if compatible with the stack
- NEVER use `useEffect` for anything that can be expressed as render logic

### Vue pack (`vue` in package.json)

- MUST use `<script setup>` + Composition API for new components
- MUST use accessible component primitives for anything with keyboard or focus behavior (`Reka UI`, `Headless UI`)
- SHOULD use CSS transitions or `<Transition>` before reaching for a JS animation library
- MUST clean up intervals, subscriptions and `AbortController` in `onUnmounted` / `onScopeDispose`
- MUST give `v-for` a stable domain key, never the array index
- SHOULD keep side effects out of computed; put them in `watch` / `watchEffect`
- より詳細な Vue の指針が別のスキルや規約にある場合はそちらを参照する（必須依存にはしない）

## Components

- MUST add an `aria-label` to icon-only buttons
- NEVER rebuild keyboard or focus behavior by hand unless explicitly requested

## Interaction

- MUST use an `AlertDialog` for destructive or irreversible actions
- SHOULD use structural skeletons for loading states
- NEVER use `h-screen`, use `h-dvh`
- MUST respect `safe-area-inset` for fixed elements
- MUST show errors next to where the action happens
- NEVER block paste in `input` or `textarea` elements

## Animation

- NEVER add animation unless it is explicitly requested
- MUST animate only compositor props (`transform`, `opacity`)
- NEVER animate layout properties (`width`, `height`, `top`, `left`, `margin`, `padding`)
- SHOULD avoid animating paint properties (`background`, `color`) except for small, local UI (text, icons)
- SHOULD use `ease-out` on entrance
- NEVER exceed `200ms` for interaction feedback
- MUST pause looping animations when off-screen
- SHOULD respect `prefers-reduced-motion`
- NEVER introduce custom easing curves unless explicitly requested
- SHOULD avoid animating large images or full-screen surfaces

## Typography

- MUST use `text-balance` for headings and `text-pretty` for body/paragraphs
- MUST use `tabular-nums` for data
- SHOULD use `truncate` or `line-clamp` for dense UI
- NEVER modify `letter-spacing` (`tracking-*`) unless explicitly requested

## Layout

- MUST use a fixed `z-index` scale (no arbitrary `z-*`)
- SHOULD use `size-*` for square elements instead of `w-*` + `h-*`

## Performance

- NEVER animate large `blur()` or `backdrop-filter` surfaces
- NEVER apply `will-change` outside an active animation

## Design

- NEVER use gradients unless explicitly requested
- NEVER use purple or multicolor gradients
- NEVER use glow effects as primary affordances
- SHOULD use Tailwind CSS default shadow scale unless explicitly requested
- MUST give empty states one clear next action
- SHOULD limit accent color usage to one per view
- SHOULD use existing theme or Tailwind CSS color tokens before introducing new ones
