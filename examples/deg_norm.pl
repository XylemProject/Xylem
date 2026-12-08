# xylem:job xylem:math.deg_norm
# xylem:function deg_norm_pl

use POSIX ();

# Python a % b: floor-mod with the sign of b (Perl's % is integer-only), CPython's float rule.
sub deg_norm_pl_pymod {
    my ($x, $y) = @_;
    my $m = POSIX::fmod($x, $y);
    if ($m != 0) {
        $m += $y if (($y < 0) xor ($m < 0));
    } else {
        $m = $y < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub deg_norm_pl {
    my ($d) = @_;
    return deg_norm_pl_pymod($d, 360);
}
