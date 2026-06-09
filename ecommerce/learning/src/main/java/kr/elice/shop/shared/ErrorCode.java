package kr.elice.shop.shared;

import org.springframework.http.HttpStatus;

/** 도메인 오류 코드입니다. 각 코드는 HTTP 상태로 매핑됩니다. */
public enum ErrorCode {

    NOT_FOUND(HttpStatus.NOT_FOUND),
    INVALID_PRICE(HttpStatus.BAD_REQUEST),
    INVALID_AMOUNT(HttpStatus.BAD_REQUEST),
    INVALID_QTY(HttpStatus.BAD_REQUEST),
    EMPTY_NAME(HttpStatus.BAD_REQUEST),
    EMPTY_CART(HttpStatus.BAD_REQUEST),
    INSUFFICIENT_STOCK(HttpStatus.CONFLICT),
    PRODUCT_ARCHIVED(HttpStatus.CONFLICT),
    INVALID_STATE_TRANSITION(HttpStatus.CONFLICT),
    PAYMENT_REQUIRED(HttpStatus.CONFLICT),
    ALREADY_PAID(HttpStatus.CONFLICT),
    PAYMENT_DECLINED(HttpStatus.PAYMENT_REQUIRED),
    REFUND_NOT_ALLOWED(HttpStatus.CONFLICT);

    private final HttpStatus status;

    ErrorCode(HttpStatus status) {
        this.status = status;
    }

    public HttpStatus status() {
        return status;
    }
}
