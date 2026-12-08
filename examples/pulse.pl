# xylem:job xylem:math.pulse
# xylem:function pulse_pl

sub pulse_pl {
    my ($x, $low, $high) = @_;
    return ($low <= $x && $x <= $high) ? 1 : 0;
}
