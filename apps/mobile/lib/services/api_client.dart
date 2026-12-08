import 'dart:convert';

import 'package:http/http.dart' as http;

typedef AccessTokenProvider = Future<String?> Function();

class SuhayaApiException implements Exception {
  const SuhayaApiException(this.message, this.statusCode);
  final String message;
  final int statusCode;

  @override
  String toString() => 'SuhayaApiException($statusCode): $message';
}

/// Authenticated REST client. The identity SDK supplies a fresh token;
/// this client never persists tokens or accepts a patient/account ID.
class SuhayaApiClient {
  SuhayaApiClient({
    required String baseUrl,
    required AccessTokenProvider tokenProvider,
    http.Client? client,
  })  : _baseUri = Uri.parse(baseUrl),
        _tokenProvider = tokenProvider,
        _client = client ?? http.Client();

  final Uri _baseUri;
  final AccessTokenProvider _tokenProvider;
  final http.Client _client;

  Future<dynamic> get(String path) => _send('GET', path);
  Future<dynamic> post(String path, Map<String, dynamic> body) => _send('POST', path, body: body);
  Future<dynamic> put(String path, Map<String, dynamic> body) => _send('PUT', path, body: body);
  Future<dynamic> patch(String path, Map<String, dynamic> body) => _send('PATCH', path, body: body);
  Future<void> delete(String path) async { await _send('DELETE', path); }

  Future<dynamic> _send(String method, String path, {Map<String, dynamic>? body}) async {
    final token = await _tokenProvider();
    if (token == null || token.isEmpty) {
      throw const SuhayaApiException('A verified sign-in session is required.', 401);
    }
    final uri = _baseUri.resolve(path);
    final request = http.Request(method, uri)
      ..headers['Accept'] = 'application/json'
      ..headers['Authorization'] = 'Bearer $token';
    if (body != null) {
      request.headers['Content-Type'] = 'application/json';
      request.body = jsonEncode(body);
    }
    final streamed = await _client.send(request);
    final response = await http.Response.fromStream(streamed);
    if (response.statusCode == 204) return null;
    final dynamic payload = response.body.isEmpty ? <String, dynamic>{} : jsonDecode(response.body);
    if (response.statusCode < 200 || response.statusCode >= 300) {
      final message = payload is Map && payload['detail'] is String
          ? payload['detail'] as String
          : 'The request could not be completed.';
      throw SuhayaApiException(message, response.statusCode);
    }
    return payload;
  }

  void close() => _client.close();
}
