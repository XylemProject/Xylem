# xylem:job xylem:math.map_range
# xylem:function map_range_pl

sub map_range_pl {
    my ($value, $in_min, $in_max, $out_min, $out_max) = @_;
    if ($in_max == $in_min) {
        return $out_min;
    }
    my $t = ($value - $in_min) / ($in_max - $in_min);
    return $out_min + ($out_max - $out_min) * $t;
}
