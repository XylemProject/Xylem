# xylem:job xylem:math.atan2_deg
# xylem:function atan2_deg_pl

sub atan2_deg_pl {
    my ($y, $x) = @_;
    my $r = atan2($y, $x) * (180.0 / 3.141592653589793);
    if ($r <= -180) {
        $r += 360;
    }
    return $r;
}
