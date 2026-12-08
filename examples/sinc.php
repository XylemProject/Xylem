<?php
// xylem:job xylem:math.sinc
// xylem:function sinc_php

function sinc_php($x)
{
    if (!(is_finite($x))) {
        return null;
    }
    if ($x == 0) {
        return 1.0;
    }
    return sin($x) / $x;
}
