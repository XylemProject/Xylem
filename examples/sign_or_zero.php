<?php
// xylem:job xylem:math.sign_or_zero
// xylem:function sign_or_zero_php

function sign_or_zero_php($x)
{
    if ($x < 0) {
        return -1;
    }
    if ($x > 0) {
        return 1;
    }
    return 0;
}
