package kr.elice.shop.shared;

import java.util.Map;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

/** 도메인 예외를 일관된 JSON 오류 응답으로 변환하는 전역 핸들러입니다. */
@RestControllerAdvice
public class ApiExceptionHandler {

    @ExceptionHandler(DomainException.class)
    public ResponseEntity<Map<String, String>> handle(DomainException ex) {
        return ResponseEntity.status(ex.code().status())
                .body(Map.of("code", ex.code().name(), "message", ex.getMessage()));
    }
}
