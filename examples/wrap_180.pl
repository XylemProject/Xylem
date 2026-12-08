# xylem:job xylem:math.wrap_180
# xylem:function wrap_180_pl

use POSIX ();

# Python a % b: floor-mod with the sign of b (Perl's % is integer-only), CPython's float rule.
sub wrap_180_pl_pymod {
    my ($x, $y) = @_;
    my $m = POSIX::fmod($x, $y);
    if ($m != 0) {
        $m += $y if (($y < 0) xor ($m < 0));
    } else {
        $m = $y < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub wrap_180_pl {
    my ($d) = @_;
    my $r = wrap_180_pl_pymod($d, 360);
    if ($r > 180) {
        $r -= 360;
    }
    return $r;
}
