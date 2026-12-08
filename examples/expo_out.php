<?php
// xylem:job xylem:math.expo_out
// xylem:function expo_out_php

function expo_out_php($t)
{
    return $t == 1 ? 1 : 1 - 2 ** (-10 * $t);
}
