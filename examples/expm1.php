<?php
// xylem:job xylem:math.expm1
// xylem:function expm1_php

function expm1_php($x)
{
    if (!(is_finite($x))) {
        return null;
    }
    return expm1($x);
}
