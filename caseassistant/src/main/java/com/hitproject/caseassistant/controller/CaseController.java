package com.hitproject.caseassistant.controller;

import java.util.Map;

import org.springframework.web.bind.annotation.CrossOrigin;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.client.RestTemplate;

@RestController
@RequestMapping("/cases")
@CrossOrigin(origins = "*")
public class CaseController {

    @PostMapping("/resolve")
    public Map resolveCase(@RequestBody Map<String, String> request) {

        RestTemplate restTemplate = new RestTemplate();

        Map response = restTemplate.postForObject(
                "http://localhost:8000/analyze",
                request,
                Map.class
        );

        return response;
    }
}
