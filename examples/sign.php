<?php
// xylem:job xylem:math.sign
// xylem:function sign_php

function sign_php($value)
{
    if ($value < 0) {
        return -1;
    }
    if ($value > 0) {
        return 1;
    }
    return 0;
}
