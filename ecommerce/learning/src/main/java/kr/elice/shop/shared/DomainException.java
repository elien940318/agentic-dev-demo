package kr.elice.shop.shared;

/**
 * 도메인 규칙 위반을 표현하는 예외입니다.
 * 웹 계층의 ApiExceptionHandler 가 HTTP 응답으로 변환합니다.
 */
public class DomainException extends RuntimeException {

    private final ErrorCode code;

    public DomainException(ErrorCode code, String message) {
        super(message);
        this.code = code;
    }

    public ErrorCode code() {
        return code;
    }
}
