# xylem:job xylem:math.lerp_angle
# xylem:function lerp_angle_pl

use POSIX ();

# Python a % b: floor-mod with the sign of b (Perl's % is integer-only), CPython's float rule.
sub lerp_angle_pl_pymod {
    my ($x, $y) = @_;
    my $m = POSIX::fmod($x, $y);
    if ($m != 0) {
        $m += $y if (($y < 0) xor ($m < 0));
    } else {
        $m = $y < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub lerp_angle_pl {
    my ($a_, $b_, $t) = @_;
    my $d = lerp_angle_pl_pymod($b_ - $a_ + 3.141592653589793, 2 * 3.141592653589793) - 3.141592653589793;
    return $a_ + $d * $t;
}
