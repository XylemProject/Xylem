<?php
// xylem:job xylem:math.expo_in
// xylem:function expo_in_php

function expo_in_php($t)
{
    return $t == 0 ? 0 : 2 ** (10 * ($t - 1));
}
