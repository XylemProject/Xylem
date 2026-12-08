<?php
// xylem:job xylem:math.cubic_out
// xylem:function cubic_out_php

function cubic_out_php($t)
{
    return 1 - (1 - $t) ** 3;
}
