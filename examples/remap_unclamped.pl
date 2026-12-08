# xylem:job xylem:math.remap_unclamped
# xylem:function remap_unclamped_pl

sub remap_unclamped_pl {
    my ($x, $in_min, $in_max, $out_min, $out_max) = @_;
    if ($in_min == $in_max) {
        return undef;
    }
    return $out_min + (($out_max - $out_min) * ($x - $in_min)) / ($in_max - $in_min);
}
