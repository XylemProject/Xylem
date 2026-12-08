# xylem:job xylem:math.remap_safe
# xylem:function remap_safe_pl

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub remap_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub remap_safe_pl {
    my ($x, $in_min, $in_max, $out_min, $out_max) = @_;
    if (!(remap_safe_pl_isfinite($x) && remap_safe_pl_isfinite($in_min) && remap_safe_pl_isfinite($in_max) && remap_safe_pl_isfinite($out_min) && remap_safe_pl_isfinite($out_max))) {
        return undef;
    }
    if ($in_min == $in_max) {
        return undef;
    }
    return $out_min + (($out_max - $out_min) * ($x - $in_min)) / ($in_max - $in_min);
}
