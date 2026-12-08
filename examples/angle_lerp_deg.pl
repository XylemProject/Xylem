# xylem:job xylem:math.angle_lerp_deg
# xylem:function angle_lerp_deg_pl

use POSIX ();

# Python a % b: floor-mod with the sign of b (Perl's % is integer-only), CPython's float rule.
sub angle_lerp_deg_pl_pymod {
    my ($x, $y) = @_;
    my $m = POSIX::fmod($x, $y);
    if ($m != 0) {
        $m += $y if (($y < 0) xor ($m < 0));
    } else {
        $m = $y < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub angle_lerp_deg_pl {
    my ($a_, $b_, $t) = @_;
    my $diff = angle_lerp_deg_pl_pymod($b_ - $a_ + 180, 360) - 180;
    return angle_lerp_deg_pl_pymod($a_ + $diff * $t, 360);
}
