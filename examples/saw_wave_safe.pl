# xylem:job xylem:math.saw_wave_safe
# xylem:function saw_wave_safe_pl

use POSIX ();

# math.floor: Python returns an int (Perl's int() truncates, so floor first).
sub saw_wave_safe_pl_floori {
    return int(POSIX::floor($_[0]));
}

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub saw_wave_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub saw_wave_safe_pl {
    my ($x) = @_;
    if (!(saw_wave_safe_pl_isfinite($x))) {
        return undef;
    }
    return $x - saw_wave_safe_pl_floori($x);
}
