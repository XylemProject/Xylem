<?php
// xylem:job xylem:math.sign_nonzero
// xylem:function sign_nonzero_php

function sign_nonzero_php($x)
{
    return ($x > 0 ? 1 : 0) - ($x < 0 ? 1 : 0);
}
