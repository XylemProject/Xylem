# xylem:job xylem:math.floor
# xylem:function floor_pl

use POSIX ();

# Python a // b: CPython's float floor-division algorithm (exact for integer inputs too).
sub floor_pl_floordiv {
    my ($x, $y) = @_;
    my $mod = POSIX::fmod($x, $y);
    my $div = ($x - $mod) / $y;
    $div -= 1.0 if $mod != 0 && (($y < 0) xor ($mod < 0));
    if ($div != 0) {
        my $fl = POSIX::floor($div);
        $fl += 1.0 if $div - $fl > 0.5;
        return $fl;
    }
    my $q = $x / $y;
    return ($q < 0 || ($q == 0 && atan2($q, -1) < 0)) ? -0.0 : 0.0;
}

sub floor_pl {
    my ($x) = @_;
    return floor_pl_floordiv($x, 1);
}
