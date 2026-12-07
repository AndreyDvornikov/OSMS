module main_top(
  input clk,
  input btn_left,
  input btn_right,
  output [7:0] o_led
);

  reg [5:0] x = 6'b110000;
  reg [5:0] y = 6'b110011;
  reg [62:0] Gseq;
  reg [5:0] init_cnt = 6'd0;

  wire out = x[0] ^ y[0];

  always @(posedge clk) begin
    if (init_cnt < 6'd63) begin
      x <= { (x[1] ^ x[0]), x[5:1] };
      y <= { (y[0] ^ y[1] ^ y[2] ^ y[5]), y[5:1] };
      Gseq <= { out, Gseq[62:1] };
      init_cnt <= init_cnt + 6'd1;
    end
  end
  reg btn_r_prev = 1'b1;
  reg btn_l_prev = 1'b1;
  reg [19:0] debounce_cnt = 20'd0;
  reg tick_10ms;
  reg [5:0] ptr;
  always @(posedge clk) begin
    if (debounce_cnt >= 20'd1_000_000 - 1) begin
        debounce_cnt <= 20'd0;
        tick_10ms <= 1'b1;
    end else begin
        debounce_cnt <= debounce_cnt + 20'd1;
        tick_10ms <= 1'b0;
    end
  end
  always @(posedge clk) begin
    if (tick_10ms) begin
      btn_r_prev <= btn_right;
      btn_l_prev <= btn_left;

      if (btn_r_prev == 1'b1 && btn_right == 1'b0)
        ptr <= (ptr == 6'd62) ? 6'd0 : ptr + 6'd1;
      else if (btn_l_prev == 1'b1 && btn_left == 1'b0)
        ptr <= (ptr == 6'd0) ? 6'd62 : ptr - 6'd1;
    end
  end
  assign o_led = ({ Gseq, Gseq } >> ptr);
endmodule