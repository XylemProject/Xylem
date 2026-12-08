<?php
// xylem:job xylem:math.bounce_out
// xylem:function bounce_out_php

function bounce_out_php($t)
{
    if ($t < 1 / 2.75) {
        return 7.5625 * $t * $t;
    }
    if ($t < 2 / 2.75) {
        return 7.5625 * ($t - 1.5 / 2.75) ** 2 + 0.75;
    }
    if ($t < 2.5 / 2.75) {
        return 7.5625 * ($t - 2.25 / 2.75) ** 2 + 0.9375;
    }
    return 7.5625 * ($t - 2.625 / 2.75) ** 2 + 0.984375;
}
