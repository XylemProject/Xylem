# xylem:job xylem:math.wrap_value
# xylem:function wrap_value_pl

use POSIX ();

# Python a % b: floor-mod with the sign of b (Perl's % is integer-only), CPython's float rule.
sub wrap_value_pl_pymod {
    my ($x, $y) = @_;
    my $m = POSIX::fmod($x, $y);
    if ($m != 0) {
        $m += $y if (($y < 0) xor ($m < 0));
    } else {
        $m = $y < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub wrap_value_pl {
    my ($value, $low, $high) = @_;
    my $span = $high - $low;
    if ($span == 0) {
        return $low;
    }
    my $offset = $value - $low;
    return $low + wrap_value_pl_pymod($offset, $span);
}
