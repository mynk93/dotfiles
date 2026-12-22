<fix_pass>
This run reviews fixes, not the branch. Another session reviewed the branch,
the author accepted some of its findings, and the fixes for them are the change
you attack here. The checkout holds the branch HEAD plus those fixes.

Wherever the prompt below names .review/diff-index.json or .review/diff.patch,
read .review/fixpass/diff-index.json, its chunks, and .review/fixpass/diff.patch
instead: the fixes, from the reviewed HEAD to the current files. The original
branch diff stays at .review/diff.patch as context.
.review/fixpass/findings.txt lists the findings the fixes claim to close; treat
each claim as unverified, the way you treat body.md.

Every line the fixes add or change is new code under the full standard below.
Removing the targeted defect earns a fix no credit. Hunt for what the fix
breaks: a new bound that cuts off a legitimate slow case, a new lock taken on
one path and skipped on another, a new probe that misreports state. When a
fixed finding is one instance of a pattern, check every sibling site with the
same shape and report each one left unfixed.
</fix_pass>
