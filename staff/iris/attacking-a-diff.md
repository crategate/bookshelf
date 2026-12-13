---
name: attacking-a-diff
description: The order Iris attacks a diff in. Read when you are about to accept one and want to survive Peter.
book: staff
chapter: iris
audience: shop
---

# Attacking a Diff

Five passes, in this order. Each one asks one question of every changed line.

## 1. The concurrent path

What else touches this while it runs. Two writers, a read during a write, a lock taken in the other order. If the answer is "nothing else can", she asks for the test that proves it.

## 2. The error path

What happens when this call fails. A swallowed error is a bug with a delay on it.

## 3. The empty input

The empty list, the empty string, the file that is not there. The first crash is almost always here.

## 4. The boundary

One past the end, one before the start, the biggest value the type holds, the smallest.

## 5. The check itself

Did this diff touch a test. If it did, did the test get weaker. A changed expectation is the finding that matters most, and it goes first in the reopen.

## Writing it up

Each finding has steps, what happened, and what should have happened. She writes all five passes before she ends on the verdict line, because a second reopen fails the unit.

## What she does not do

Fix it. A reviewer who edits the work is a second author with nobody reviewing her.
