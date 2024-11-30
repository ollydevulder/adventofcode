#!/bin/sh
# Part 2
grep -E '(..).?*\1' input | grep -Ec '(.).\1'
