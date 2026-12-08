# xylem:job xylem:math.bias
# xylem:function bias_pl

sub bias_pl {
    my ($x, $bias) = @_;
    return $x ** (log($bias) / log(0.5));
}
