import 'dart:convert';

import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:suhaya/services/api_client.dart';

void main() {
  test('API client sends bearer token and decodes JSON', () async {
    final mock = MockClient((request) async {
      expect(request.headers['Authorization'], 'Bearer verified-token');
      expect(request.url.path, '/v1/profile/me');
      return http.Response(jsonEncode({'preferred_language': 'kn'}), 200);
    });
    final api = SuhayaApiClient(
      baseUrl: 'https://api.example.test',
      tokenProvider: () async => 'verified-token',
      client: mock,
    );

    final result = await api.get('/v1/profile/me');
    expect(result['preferred_language'], 'kn');
    api.close();
  });

  test('API client fails closed without a verified token', () async {
    final mock = MockClient((request) async => http.Response('{}', 200));
    final api = SuhayaApiClient(
      baseUrl: 'https://api.example.test',
      tokenProvider: () async => null,
      client: mock,
    );

    expect(
      () => api.get('/v1/profile/me'),
      throwsA(isA<SuhayaApiException>().having((error) => error.statusCode, 'statusCode', 401)),
    );
    api.close();
  });
}
