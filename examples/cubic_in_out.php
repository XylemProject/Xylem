<?php
// xylem:job xylem:math.cubic_in_out
// xylem:function cubic_in_out_php

function cubic_in_out_php($t)
{
    return $t < 0.5 ? 4 * $t * $t * $t : 1 - 4 * (1 - $t) ** 3;
}
