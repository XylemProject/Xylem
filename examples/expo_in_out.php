<?php
// xylem:job xylem:math.expo_in_out
// xylem:function expo_in_out_php

function expo_in_out_php($t)
{
    if ($t == 0) {
        return 0;
    }
    if ($t == 1) {
        return 1;
    }
    if ($t < 0.5) {
        return 0.5 * 2 ** (20 * $t - 10);
    }
    return 1 - 0.5 * 2 ** (-20 * $t + 10);
}
