# xylem:job xylem:math.deg_lerp
# xylem:function deg_lerp_pl

use POSIX ();

# Python a % b: floor-mod with the sign of b (Perl's % is integer-only), CPython's float rule.
sub deg_lerp_pl_pymod {
    my ($x, $y) = @_;
    my $m = POSIX::fmod($x, $y);
    if ($m != 0) {
        $m += $y if (($y < 0) xor ($m < 0));
    } else {
        $m = $y < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub deg_lerp_pl {
    my ($a_, $b_, $t) = @_;
    my $d = deg_lerp_pl_pymod($b_ - $a_ + 180, 360) - 180;
    return $a_ + $d * $t;
}
