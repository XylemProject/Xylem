<?php
// xylem:job xylem:math.noise1
// xylem:function noise1_php

function noise1_php($x)
{
    $i = (int)floor($x);
    $f = $x - $i;
    $a = (float)(($i * 1103515245 + 12345) & 0x7FFFFFFF) / 0x7FFFFFFF;
    $b = (float)((($i + 1) * 1103515245 + 12345) & 0x7FFFFFFF) / 0x7FFFFFFF;
    $u = $f * $f * (3 - 2 * $f);
    return $a + ($b - $a) * $u;
}
