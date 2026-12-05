`o??v???y` <br>
Answer to this is 5<br>
such as `ovyvo`<br>
starting a `o`, it has to include `v`<br>
this is 4 chars long so _could_ repeat and the steps would be 4<br>
but if we check the pattern against the rest of the string it will fail<br>
`o??v???*y*`<br>
`o??vo??*v*`<br>
so then we take the next `?`_as the next colour_<br>
`o??v???y`<br>
`o??v?o??`<br>
this passes, so the shortest string is<br>
`o??v?`<br>
which is 5<br>
this will work for string _starting_ with a colour
<br>
<br>
to implement this, i'll need a method that gets the first string of colour to colour<br>
then a method to validate a string passes against a wildcard sequence<br>
then, if the validation fails, add the next character from the original string, check again, and repeat until the end<br>
**we can always ignore a wildcard at the end of the string. the sequence will repeat before it and always be valid**<br>
this will work for the above string, but will fail for something like:<br>
`o??????v`<br>
because the above will yield `o??????v` as the initial checking string<br>
however, `ov` would be valid<br>
because of this, maybe could use the naive approach of taking the first char as an instruction, repeating that, validating<br>
then if that fails, take the next colour(?)<br>
so here, we'd take `o`, check, this would fail, then take `v`<br>
`ov` would then pass<br>
<br>
if we try this on the above example:<br>
`o??v???y`<br>
we'd take `o`, that would fail, then `ov`, that would fail, then `ovy` which would also fail, so that won't work.<br>
we could combine the two methods. I think the `o??????v` example can be made a general case, where the pattern starts and ends with colours, but entirely contains wildcards and therefore _may_ be able to be reduced using the above naive method<br>
<br>
Going back to the point of barcodes ending with `?`, this can be made recursive, so `?y?v???` is equivalent to `?y?v`<br>

in the first example we looked at, we need to consider if the first character is a question mark. I need to figure out if the colour to use for this is the _next_ colour or the _last_ colour. I'll implement all of the above, and we should be left with case that start with `?`


Ended up binning all of this off to do a brute force recursion method which worked until I saw part 2 :'(