#!/usr/bin/env nu

open input.txt
  | lines
  | into int
  | uniq --count
  | sort-by count --reverse
  | first 3
  | get value
  | math product
