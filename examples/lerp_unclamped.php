<?php
// xylem:job xylem:math.lerp_unclamped
// xylem:function lerp_unclamped_php

function lerp_unclamped_php($a, $b, $t)
{
    return $a + ($b - $a) * $t;
}
